# Reprezentace znalostí a expertní systémy

![Shrnutí obsahu o symbolické AI](../../../../translated_images/cs/ai-symbolic.715a30cb610411a6.webp)

> Sketchnote od [Tomomi Imura](https://twitter.com/girlie_mac)

Snaha o umělou inteligenci vychází z hledání znalostí, které nám pomáhají porozumět světu podobně jako lidé. Jak toho ale lze dosáhnout?

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ai/quiz/3)

V počátcích AI byl populární přístup shora dolů k vytváření inteligentních systémů (probíraný v předchozí lekci) Spočíval v získávání znalostí od lidí do podoby čitelné pro počítač a jejich následném využití k automatickému řešení problémů. Tento přístup vycházel ze dvou hlavních myšlenek:

* Reprezentace znalostí
* Usuzování

## Reprezentace znalostí

Jedním z důležitých konceptů symbolické AI jsou **znalosti**. Je důležité rozlišovat znalosti od *informací* nebo *dat*. Lze například říci, že knihy obsahují znalosti, protože je můžeme studovat a stát se odborníky. To, co knihy obsahují, se však ve skutečnosti označuje jako *data*, a čtením knih a začleňováním těchto dat do našeho modelu světa je převádíme na znalosti.

> ✅ **Znalosti** jsou tím, co máme v hlavě a co představuje naše porozumění světu. Získáváme je aktivním procesem **učení** , který začleňuje jednotlivé informace, jež přijímáme, do našeho aktivního modelu světa.

Nejčastěji znalosti přesně nedefinujeme, ale propojujeme je s dalšími souvisejícími pojmy pomocí [pyramidy DIKW](https://en.wikipedia.org/wiki/DIKW_pyramid). Obsahuje následující pojmy:

* **Data** jsou zaznamenána na fyzických médiích, například jako psaný text nebo mluvená slova. Data existují nezávisle na lidech a lze je mezi nimi předávat.
* **Informace** jsou tím, jak si v hlavě vykládáme data. Když například slyšíme slovo *počítač*, , máme určitou představu o tom, co to je.
* **Znalosti** vznikají začleněním informací do našeho modelu světa. Jakmile se například naučíme, co je počítač, začneme si vytvářet představu o tom, jak funguje, kolik stojí a k čemu se dá použít. Tato síť vzájemně souvisejících pojmů tvoří naše znalosti.
* **Moudrost** představuje další úroveň našeho porozumění světu a odpovídá *metaznalostem*, například určité představě o tom, jak a kdy bychom měli znalosti použít.

<img src="../../../../translated_images/cs/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Obrázek [z Wikipedie](https://commons.wikimedia.org/w/index.php?curid=37705247), autor Longlivetheux – vlastní dílo, CC BY-SA 4.0*

Problém **reprezentace znalostí** tedy spočívá v nalezení účinného způsobu, jak znalosti reprezentovat uvnitř počítače jako data, aby je bylo možné automaticky využívat. Lze si to představit jako spektrum:

![Spektrum reprezentace znalostí](../../../../translated_images/cs/knowledge-spectrum.b60df631852c0217.webp)

> Obrázek od [Dmitrije Soshnikova](http://soshnikov.com)

* Vlevo jsou velmi jednoduché typy reprezentace znalostí, které počítače dokážou účinně využívat. Nejjednodušší je algoritmická reprezentace, kdy jsou znalosti zachyceny počítačovým programem. Není to však nejlepší způsob reprezentace znalostí, protože je nepružný. Znalosti v naší hlavě často nemají algoritmickou podobu.
* Vpravo jsou reprezentace, jako je přirozený text. Ten je nejmocnější, ale nelze ho použít k automatickému usuzování.

> ✅ Zamyslete se na chvíli nad tím, jak si v hlavě reprezentujete znalosti a převádíte je do poznámek. Existuje nějaký formát, který vám pomáhá si je dobře zapamatovat?

## Klasifikace reprezentací znalostí v počítači

Různé metody počítačové reprezentace znalostí můžeme rozdělit do následujících kategorií:

* **Síťové reprezentace** vycházejí ze skutečnosti, že v hlavě máme síť vzájemně propojených pojmů. Můžeme se pokusit vytvořit stejnou síť v počítači jako graf – takzvanou **sémantickou síť**.

1. **Trojice objekt–atribut–hodnota** neboli **dvojice atribut–hodnota**. Protože graf lze v počítači reprezentovat jako seznam uzlů a hran, můžeme sémantickou síť vyjádřit seznamem trojic obsahujících objekty, atributy a hodnoty. O programovacích jazycích můžeme například vytvořit následující trojice:

Objekt | Atribut | Hodnota
-------|-----------|------
Python | je | Dynamically-Typed-Language
Python | vynalezl | Guido van Rossum
Python | syntaxe bloků | odsazení
Dynamically-Typed-Language | přiřazuje | typy hodnotám za běhu

> ✅ Zamyslete se, jak lze trojice použít k reprezentaci dalších typů znalostí.

2. **Hierarchické reprezentace** zdůrazňují, že si v hlavě často vytváříme hierarchii objektů. Víme například, že kanár je pták a že všichni ptáci mají křídla. Máme také určitou představu o tom, jakou barvu kanár obvykle mívá a jakou rychlostí létá.

   - **Reprezentace pomocí rámců** zachycuje každý objekt nebo třídu objektů jako **rámec** obsahující **sloty**. Sloty mohou mít výchozí hodnoty, omezení hodnot nebo uložené procedury, které lze zavolat pro získání hodnoty slotu. Všechny rámce tvoří hierarchii podobnou hierarchii objektů v objektově orientovaných programovacích jazycích.
   - **Scénáře** jsou zvláštním typem rámců, které reprezentují složité situace vyvíjející se v čase.

**Python**

Slot | Hodnota | Výchozí hodnota | Interval |
-----|-------|---------------|----------|
Název | Python | | |
Je typem | Dynamically-Typed-Language | | |
Zápis proměnných | | CamelCase | |
Délka programu | | | 5–5000 řádků |
Syntaxe bloků | Odsazení | | |

3. **Procedurální reprezentace** zachycuje znalosti jako seznam akcí, které lze provést, když nastane určitá podmínka.
   - Produkční pravidla jsou příkazy typu pokud–pak, které nám umožňují vyvozovat závěry. Jednoduché pravidlo může například znít **POKUD** má zvíře peří **PAK** ho zařaď mezi ptáky. Pravidla v reálném světě mívají výjimky, proto by je odborníci měli zkontrolovat, než se na ně systém začne spoléhat.
   - Za další formu procedurální reprezentace lze považovat algoritmy, ale v systémech založených na znalostech se téměř nikdy nepoužívají přímo.

4. **Logiku** původně navrhl Aristoteles jako způsob reprezentace univerzálního lidského poznání.
   - Predikátová logika je jako matematická teorie příliš bohatá na to, aby ji bylo možné počítačově zpracovat, proto se obvykle používá jen její podmnožina, například Hornovy klauzule používané v Prologu.
   - Deskripční logika je rodina logických systémů používaných k reprezentaci hierarchií objektů a k usuzování o nich i o distribuovaných reprezentacích znalostí, jako je *sémantický web*.

## Expertní systémy

Jedním z prvních úspěchů symbolické AI byly takzvané **expertní systémy** – počítačové systémy navržené tak, aby působily jako odborník v určité omezené problémové oblasti. Byly založeny na **znalostní bázi** získané od jednoho nebo více lidských odborníků, a obsahovaly **inferenci** , která nad ní prováděla určité usuzování.

![Architektura člověka](../../../../translated_images/cs/arch-human.5d4d35f1bba3ab1c.webp) | ![Systém založený na znalostech](../../../../translated_images/cs/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Zjednodušená struktura lidské nervové soustavy | Architektura systému založeného na znalostech

Expertní systémy jsou sestaveny podobně jako systém lidského uvažování, který obsahuje **krátkodobou paměť** a **dlouhodobou paměť**. . Podobně v systémech založených na znalostech rozlišujeme následující součásti:

* **Paměť problému**: obsahuje znalosti o právě řešeném problému, například teplotu nebo krevní tlak pacienta, případně informaci o tom, zda má zánět. Tyto znalosti se také označují jako **statické znalosti**, , protože zachycují aktuální stav toho, co o problému víme – takzvaný *stav problému*.
* **Znalostní báze**: představuje dlouhodobé znalosti o problémové oblasti. Získává se ručně od lidských odborníků a při jednotlivých konzultacích se nemění. Protože nám umožňuje přecházet z jednoho stavu problému do druhého, označuje se také jako **dynamické znalosti**.
* **Inferenční mechanismus**: řídí celý proces prohledávání stavového prostoru problému a v případě potřeby klade uživateli otázky. Odpovídá také za nalezení správných pravidel, která se mají použít v každém stavu.

Jako příklad uveďme následující expertní systém, který určuje zvíře podle jeho fyzických vlastností:

![Strom AND-OR](../../../../translated_images/cs/AND-OR-Tree.5592d2c70187f283.webp)

> Obrázek od [Dmitrije Soshnikova](http://soshnikov.com)

Tento diagram se nazývá **strom AND-OR**, a graficky znázorňuje soubor produkčních pravidel. Nakreslení stromu je užitečné při počátečním získávání znalostí od odborníka. Pro reprezentaci znalostí v počítači je praktičtější použít pravidla:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Můžete si všimnout, že každá podmínka na levé straně pravidla i akce jsou v podstatě (OAV) trojice objekt–atribut–hodnota. **Pracovní paměť** obsahuje sadu OAV trojic odpovídajících právě řešenému problému. Modul **pravidel** vyhledává pravidla, jejichž podmínky jsou splněny, a použije je; tím přidá do pracovní paměti další trojici.

> ✅ Vytvořte vlastní strom AND-OR na téma, které vás zajímá!

### Dopředné a zpětné usuzování

Výše popsaný proces se nazývá **dopředné usuzování**. Začíná počátečními údaji o problému dostupnými v pracovní paměti a poté opakuje následující cyklus usuzování:

1. Pokud je cílový atribut přítomen v pracovní paměti, zastavte se a uveďte výsledek
2. Vyhledejte všechna pravidla, jejichž podmínka je právě splněna – získáte **konfliktní množinu** pravidel.
3. Proveďte **rozřešení konfliktu** – vyberte pravidlo, které se v tomto kroku provede. Existují různé strategie rozřešení konfliktu:
   - Vyberte první použitelné pravidlo ve znalostní bázi
   - Vyberte náhodné pravidlo
   - Vyberte *konkrétnější* pravidlo, tedy takové, které splňuje nejvíce podmínek na „levé straně“ (LHS)
4. Použijte vybrané pravidlo a vložte novou znalost do stavu problému
5. Opakujte postup od kroku 1.

V některých případech však můžeme chtít začít bez jakýchkoli znalostí o problému a klást otázky, které nám pomohou dospět k závěru. Například při lékařské diagnostice obvykle neprovádíme všechna vyšetření předem, ještě než začneme pacienta diagnostikovat. Vyšetření chceme provést až ve chvíli, kdy je třeba učinit rozhodnutí.

Tento proces lze modelovat pomocí **zpětného usuzování**. Je řízeno **cílem** – hodnotou atributu, kterou se snažíme zjistit:

1. Vyberte všechna pravidla, která nám mohou poskytnout hodnotu cíle (tedy ta, která mají cíl na RHS („pravé straně“)) – tím získáme konfliktní množinu
1. Pokud pro tento atribut neexistují žádná pravidla nebo pravidlo říká, že se máme na hodnotu zeptat uživatele, zeptejte se; v opačném případě:
1. Pomocí strategie rozřešení konfliktu vyberte pravidlo, které použijeme jako *hypotézu* – pokusíme se ji dokázat
1. Opakujte tento postup pro všechny atributy na LHS pravidla a pokoušejte se je dokázat jako cíle
1. Pokud proces v kterémkoli okamžiku selže, použijte v kroku 3 jiné pravidlo.

> ✅ Ve kterých situacích je vhodnější dopředné usuzování? A kdy zpětné usuzování?

### Implementace expertních systémů

Expertní systémy lze implementovat pomocí různých nástrojů:

* Napíšeme je přímo v nějakém vysokoúrovňovém programovacím jazyce. To není nejlepší řešení, protože hlavní výhodou systému založeného na znalostech je oddělení znalostí od usuzování a odborník na danou problémovou oblast by potenciálně měl být schopen psát pravidla, aniž by rozuměl podrobnostem procesu usuzování
* Použijeme **prostředí pro expertní systémy**, tedy systém speciálně navržený k naplnění znalostmi pomocí jazyka pro reprezentaci znalostí.

## ✍️ Cvičení: Usuzování o zvířatech

Podívejte se na [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) kde najdete příklad implementace expertního systému s dopředným a zpětným usuzováním.

> **Poznámka**: Tento příklad je poměrně jednoduchý a pouze ukazuje, jak expertní systém vypadá. Jakmile začnete takový systém vytvářet, jeho *inteligentní* chování si všimnete až po dosažení určitého počtu pravidel, zhruba 200 a více. Pravidla se časem stanou příliš složitými na to, abyste si je všechna udrželi v hlavě, a možná vás začne zajímat, proč systém činí určitá rozhodnutí. Důležitou vlastností systémů založených na znalostech však je, že vždy můžete *vysvětlit* přesně, jak bylo kterékoli z těchto rozhodnutí učiněno.

## Ontologie a sémantický web

Na konci 20. století vznikla iniciativa využít reprezentaci znalostí k anotování internetových zdrojů, aby bylo možné vyhledávat zdroje odpovídající velmi konkrétním dotazům. Tato iniciativa se nazývala **sémantický web**, a opírala se o několik konceptů:

- Speciální reprezentace znalostí založená na **[deskripční logice](https://en.wikipedia.org/wiki/Description_logic)** (DL). Podobá se reprezentaci znalostí pomocí rámců, protože vytváří hierarchii objektů s vlastnostmi, má však formální logickou sémantiku a podporuje usuzování. Existuje celá rodina deskripčních logik, které vyvažují vyjadřovací schopnosti a algoritmickou složitost usuzování.
- Distribuovaná reprezentace znalostí, v níž jsou všechny pojmy reprezentovány globálním identifikátorem zvaným IRI, což umožňuje vytvářet hierarchie znalostí přesahující hranice internetu.
- Rodina standardů pro popis znalostí: RDF (Resource Description Framework), RDFS (RDF Schema)a OWL (Web Ontology Language). RDF lze zapisovat v několika textových formátech, například Turtle a RDF/XML, takže se neomezuje pouze na XML.

Základním pojmem sémantického webu je pojem **ontologie**. Označuje explicitní specifikaci problémové domény pomocí určité formální reprezentace znalostí. Nejjednodušší ontologie může být jen hierarchií objektů v problémové doméně, složitější ontologie však zahrnují pravidla, která lze použít k odvozování.

RDF ukládá každý fakt jako **trojici**: subjekt, predikát, objekt. Subjekty a predikáty se obvykle identifikují pomocí IRI, které vypadají jako webové adresy. Objektem může být IRI nebo prostá hodnota, například datum. Tyto ilustrativní trojice například uvádějí datum vytvoření a tvůrce:

<img src="../../../../translated_images/cs/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ Identifikátor `example.com` data vytvoření je ilustrativní, nikoli standardizovaný termín. Identifikátor tvůrce je termín ze slovníku Dublin Core.

Trojice RDF se podobají trojicím objekt–atribut–hodnota z dřívější části této lekce, ale používají jiné názvy. Subjekt RDF zastává roli dřívějšího objektu, predikát roli atributu a objekt RDF roli hodnoty.

Ve složitějším případě, kdy chceme definovat seznam tvůrců, můžeme použít některé datové struktury definované v RDF.

<img src="../../../../translated_images/cs/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Výše uvedená schémata vytvořil [Dmitry Soshnikov](http://soshnikov.com)

Pokrok ve vývoji sémantického webu se do jisté míry zpomalil v důsledku úspěchu vyhledávačů a technik zpracování přirozeného jazyka, které umožňují získávat strukturovaná data z textu. V některých oblastech však stále probíhá značné úsilí o údržbu ontologií a znalostních bází. Za zmínku stojí několik projektů:

* [WikiData](https://wikidata.org/) je soubor strojově čitelných znalostních bází spojených s Wikipedií. Většina dat se získává z *infoboxů*, – částí strukturovaného obsahu na stránkách Wikipedie. Můžete [dotazovat](https://query.wikidata.org/) se na Wikidata pomocí SPARQL, speciálního dotazovacího jazyka pro sémantický web. Zde je ukázkový dotaz, který zobrazuje nejoblíbenější barvy očí u lidí:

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

* [DBpedia](https://www.dbpedia.org/) je další podobný projekt jako WikiData.

> ✅ Pokud chcete experimentovat s vytvářením vlastních ontologií nebo otevíráním těch stávajících, existuje skvělý vizuální editor ontologií s názvem [Protégé](https://protege.stanford.edu/). Stáhněte si ho nebo ho používejte online.

<img src="../../../../translated_images/cs/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Editor Web Protégé s otevřenou ontologií rodiny Romanovců. Snímek obrazovky pořídil Dmitry Soshnikov*

## ✍️ Cvičení: Rodinná ontologie


Podívejte se na [sešit s rodinnou ontologií](FamilyOntology.ipynb) s příkladem použití technik sémantického webu k odvozování rodinných vztahů. Vezmeme rodokmen zaznamenaný v běžně používaném formátu GEDCOM a ontologii rodinných vztahů a vytvoříme graf všech rodinných vztahů pro zadanou skupinu osob.

## Microsoft Concept Graph

Ve většině případů se ontologie pečlivě vytvářejí ručně. Je však také možné **získávat** ontologie z nestrukturovaných dat, například z textů v přirozeném jazyce.

Jeden takový pokus uskutečnila společnost Microsoft Research a jeho výsledkem byl projekt [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (Probase).

Jde o rozsáhlou sbírku entit seskupených pomocí `is-a` vztahu dědičnosti. Umožňuje odpovídat na otázky typu „Co je Microsoft?“ – odpověď může znít například „společnost s pravděpodobností 0,87 a značka s pravděpodobností 0,75“.

Původní projekt také nabízel ke stažení textový soubor dvojic entit. Níže uvedené cvičení používá ConceptNet namísto původního rozhraní API Microsoft Concept Graph.

## ✍️ Cvičení: Graf pojmů

Vyzkoušejte [sešit Concept Graph](MSConceptGraph.ipynb) a prozkoumejte, jak mohou vztahy v ConceptNetu pomoci roztřídit články zpráv do několika kategorií.

## Závěr

V současnosti se umělá inteligence často považuje za synonymum pro *strojové učení* nebo *neuronové sítě*. Člověk však také používá explicitní uvažování, které neuronové sítě v současnosti nezvládají. V reálných projektech se explicitní uvažování stále používá k provádění úloh, které vyžadují vysvětlení nebo možnost řídit chování systému kontrolovaným způsobem.

## 🚀 Výzva

V sešitu Rodinná ontologie, který patří k této lekci, si můžete vyzkoušet další rodinné vztahy. Pokuste se v rodokmenu objevit nová propojení mezi lidmi.

## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Opakování a samostudium

Proveďte rešerši na internetu a zjistěte, ve kterých oblastech se lidé pokoušeli znalosti kvantifikovat a kodifikovat. Podívejte se na Bloomovu taxonomii a vraťte se v dějinách zpět, abyste zjistili, jak se lidé snažili porozumět světu. Prozkoumejte práci Linného na vytvoření taxonomie organismů a všimněte si, jak Dmitrij Mendelejev vytvořil způsob popisu a třídění chemických prvků. Jaké další zajímavé příklady najdete?

**Zadání**: [Vytvořte ontologii](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->