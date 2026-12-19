# Multiagentní systémy

Jedním z možných způsobů dosažení inteligence je takzvaný **emergentní** (neboli **synergický**) přístup, který vychází ze skutečnosti, že kombinované chování mnoha poměrně jednoduchých agentů může vést k celkově komplexnějšímu (či inteligentnějšímu) chování systému jako celku. Teoreticky se tento přístup opírá o principy [kolektivní inteligence](https://en.wikipedia.org/wiki/Collective_intelligence), [emergentismu](https://en.wikipedia.org/wiki/Emergentism) a [evoluční kybernetiky](https://en.wikipedia.org/wiki/Global_brain), podle nichž získávají systémy vyšší úrovně určitou přidanou hodnotu, jsou-li správně sestaveny ze systémů nižší úrovně (takzvaného *principu přechodu k metasystému*).

## [Kvíz před přednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Směr **multiagentních systémů** se v oblasti AI objevil v 90. letech jako reakce na rozvoj internetu a distribuovaných systémů. Jedna z klasických učebnic AI, [Umělá inteligence: Moderní přístup](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), představuje pohled klasické AI z hlediska multiagentních systémů.

Ústředním pojmem multiagentního přístupu je **agent** – entita, která existuje v určitém **prostředí**, , které může vnímat a na něž může působit. Jde o velmi širokou definici a existuje mnoho různých typů a klasifikací agentů:

* Podle schopnosti uvažovat:
   - **Reaktivní** agenti se obvykle chovají jednoduše, na požadavek odpovídají reakcí
   - **Deliberativní** agenti využívají určitý druh logického uvažování a/nebo schopnosti plánovat
* Podle toho, kde agent vykonává svůj kód:
   - **Statické** agenti pracují na vyhrazeném síťovém uzlu
   - **Mobilní** agenti mohou přesouvat svůj kód mezi síťovými uzly
* Podle chování:
   - **Pasivní agenti** nemají konkrétní cíle. Mohou reagovat na vnější podněty, ale sami žádnou činnost neiniciují. 
   - **Aktivní agenti** mají cíle, o jejichž dosažení usilují
   - **Kognitivní agenti** zahrnují komplexní plánování a uvažování

Multiagentní systémy se dnes používají v řadě aplikací:

* Ve hrách využívá mnoho nehráčských postav nějakou formu AI, a lze je tedy považovat za inteligentní agenty
* Při tvorbě videa se vykreslování složitých 3D scén s davy obvykle provádí pomocí multiagentní simulace
* Při modelování systémů se multiagentní přístup používá k simulaci chování komplexního modelu. Úspěšně se například využil k předpovídání šíření onemocnění COVID-19 po celém světě. Podobný přístup lze použít k modelování městské dopravy a ke zkoumání její reakce na změny dopravních pravidel.
* Ve složitých automatizačních systémech může každé zařízení fungovat jako nezávislý agent, díky čemuž je celý systém méně monolitický a odolnější.

Nebudeme se multiagentním systémům podrobně věnovat, ale podíváme se na jeden příklad **multiagentního modelování**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) je prostředí pro multiagentní modelování založené na upravené verzi jazyka [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) . Tento jazyk byl vytvořen k výuce programovacích konceptů dětí a umožňuje ovládat agenta zvaného **želva**, , který se může pohybovat a zanechávat za sebou stopu. Díky tomu lze vytvářet složité geometrické útvary, které názorně ukazují chování agenta.

V NetLogu můžeme pomocí příkazu `create-turtles` vytvořit mnoho želv. Poté můžeme všem želvám zadat, aby provedly nějakou činnost (v následujícím příkladu se každá želva posune o 10 kroků vpřed):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Samozřejmě není zajímavé, když všechny želvy dělají totéž, proto můžeme želvy `ask` seskupovat, například ty, které se nacházejí poblíž určitého bodu. Můžeme také vytvářet želvy různých *druhů* pomocí příkazu `breed [cats cat]` . Zde `cat` je název druhu a je třeba zadat jednotné i množné číslo, protože různé příkazy pro přehlednost používají různé tvary.

> ✅ Nebudeme se učit samotný jazyk NetLogo – pokud se chcete dozvědět více, navštivte skvělý zdroj [Interaktivní slovník NetLogo pro začátečníky](https://ccl.northwestern.edu/netlogo/bind/) .

Můžete si [stáhnout](https://ccl.northwestern.edu/netlogo/download.shtml) a nainstalovat NetLogo a vyzkoušet si ho.

### Knihovna modelů

Skvělé na NetLogu je, že obsahuje knihovnu funkčních modelů, které si můžete vyzkoušet. Přejděte do nabídky **Soubor &rightarrow; Knihovna modelů**, a můžete si vybrat z mnoha kategorií modelů.

<img alt="NetLogo Models Library" src="../../../../../translated_images/cs/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Snímek obrazovky knihovny modelů, autor Dmitry Soshnikov

Můžete otevřít některý z modelů, například **Biology &rightarrow; Flocking**.

### Hlavní principy

Po otevření modelu se zobrazí hlavní obrazovka NetLoga. Zde je ukázkový model popisující populaci vlků a ovcí při omezených zdrojích (trávy).

![Hlavní obrazovka NetLoga](../../../../../translated_images/cs/NetLogo-Main.32653711ec1a01b3.webp)

> Snímek obrazovky: Dmitry Soshnikov

Na této obrazovce vidíte:

* část **Rozhraní** , která obsahuje:
  - Hlavní plochu, na které žijí všichni agenti
  - Různé ovládací prvky: tlačítka, posuvníky atd.
  - Grafy, které lze použít k zobrazení parametrů simulace
* kartu **Kód** s editorem, do něhož můžete zadat program v NetLogu

Rozhraní ve většině případů obsahuje tlačítko **Nastavení** , které inicializuje stav simulace, a tlačítko **Spustit** , které zahájí běh simulace. Obsluhují je příslušné obslužné funkce v kódu, které vypadají takto:

```netlogo
to go
...
end
```

Svět NetLoga tvoří následující objekty:

* **Agenti** (želvy) , které se mohou pohybovat po ploše a něco dělat. Agentům zadáváte příkazy pomocí `ask turtles [...]` syntaxe a kód v závorkách vykonají všichni agenti v *režimu želvy*.
* **Políčka** jsou čtvercové oblasti plochy, na kterých žijí agenti. Můžete se odkazovat na všechny agenty na stejném políčku nebo měnit barvu políčka a některé další vlastnosti. Můžete jim také zadat příkaz `ask patches` k provedení určité činnosti.
* **Pozorovatel** je jedinečný agent, který řídí svět. Obslužné funkce všech tlačítek se vykonávají v *režimu pozorovatele*.

> **Poznámka:** V NetLogu příkaz `ask` zadává příkazy každému agentovi ve skupině (například všem želvám) postupně, v náhodném pořadí, nikoli všem najednou. Pořadí může ovlivnit výsledky (viz [programovací příručka NetLogo](https://docs.netlogo.org/programming.html#ask)). I přesto stačí napsat trochu kódu pro jednotlivé agenty, aby vzniklo komplexní chování celé simulace.

### Hejno

Jako příklad multiagentního chování se podívejme na **[hejnové chování](https://en.wikipedia.org/wiki/Flocking_(behavior))**. . Jde o komplexní vzorec chování, který se velmi podobá způsobu, jakým létají hejna ptáků. Když je pozorujete, můžete si myslet, že se řídí nějakým kolektivním algoritmem nebo že mají určitou formu *kolektivní inteligence*. . Toto komplexní chování však vzniká tak, že každý jednotlivý agent (v tomto případě *pták*) pozoruje pouze několik dalších agentů v malé vzdálenosti a řídí se třemi jednoduchými pravidly:

* **Zarovnání** – směřuje k průměrnému směru pohybu sousedních agentů
* **Soudržnost** – snaží se směřovat k průměrné poloze sousedů (*přitažlivost na velkou vzdálenost*)
* **Rozestup** – když se příliš přiblíží k ostatním ptákům, snaží se od nich vzdálit (*odpuzování na krátkou vzdálenost*)

Můžete spustit příklad hejnového chování a pozorovat, jak se chová. Můžete také upravit parametry, například *míru rozestupu*, nebo *zorný dosah*, , který určuje, jak daleko každý pták vidí. Všimněte si, že když snížíte zorný dosah na 0, všichni ptáci oslepnou a hejnové chování ustane. Pokud snížíte rozestup na 0, všichni ptáci se shromáždí v jedné přímce.

> ✅ Přejděte na kartu **Kód** a podívejte se, kde jsou v kódu implementována tři pravidla hejnového chování (zarovnání, soudržnost a rozestup) . Všimněte si, že se odkazujeme pouze na agenty, kteří jsou v zorném poli.

### Další modely k vyzkoušení

Můžete vyzkoušet ještě několik dalších zajímavých modelů:

* **Umění &rightarrow; Fireworks** ukazuje, jak lze ohňostroj považovat za kolektivní chování jednotlivých proudů jisker
* **Společenské vědy &rightarrow; Traffic Basic** a **Společenské vědy &rightarrow; Traffic Grid** zobrazují model městského provozu na jednorozměrné a dvourozměrné síti se semafory nebo bez nich. Každé auto v simulaci se řídí těmito pravidly:
   - Pokud je prostor před ním volný, zrychlí (až na určitou maximální rychlost)
   - Pokud před sebou spatří překážku, zabrzdí (a můžete nastavit, jak daleko řidič vidí)
* **Společenské vědy &rightarrow; Party** ukazuje, jak se lidé během koktejlového večírku sdružují do skupin. Můžete najít kombinaci parametrů, která vede k nejrychlejšímu růstu spokojenosti skupiny.

Jak vidíte na těchto příkladech, multiagentní simulace mohou být velmi užitečným způsobem, jak porozumět chování komplexního systému složeného z jednotlivců, kteří se řídí stejnou nebo podobnou logikou. Lze je také použít k řízení virtuálních agentů, například [NPC](https://en.wikipedia.org/wiki/NPC) v počítačových hrách nebo agentů v animovaných 3D světech.

## Deliberativní agenti

Výše popsaní agenti jsou velmi jednoduchí a reagují na změny prostředí pomocí nějakého algoritmu. Jde tedy o **reaktivní agenty**. . Někdy však agenti dokážou uvažovat a plánovat své jednání; v takovém případě se nazývají **deliberativní**.

Hypotetickým příkladem je osobní agent, kterého někdo požádá o naplánování cesty. Mohl by kontaktovat další agenty, které smí využívat, například agenty leteckých společností a hotelů, zjistit dostupné lety a ceny hotelů a pokusit se vyjednat výhodnou cenu. Než cokoli rezervuje nebo zaplatí, měl by plán ukázat svému uživateli a počkat na jeho výslovný souhlas. Jeho přístup a činnost by měly být omezeny na to, co daný úkol vyžaduje.

K tomu agenti potřebují **komunikovat**. . Aby spolu mohli úspěšně komunikovat, potřebují:

* některé **standardní jazyky pro výměnu znalostí**, například [Knowledge Interchange Format](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) a [Knowledge Query and Manipulation Language](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Tyto jazyky jsou navrženy na základě [teorie řečových aktů](https://en.wikipedia.org/wiki/Speech_act).
* Tyto jazyky by měly zahrnovat také určité **protokoly pro vyjednávání**, založené na různých **typech aukcí**.
* společnou **ontologii** , která se používá, aby agenti označovali stejné pojmy a znali jejich sémantiku
* způsob, jak **zjistit** , co různí agenti dokážou, rovněž založený na nějaké ontologii

Deliberativní agenti jsou mnohem komplexnější než reaktivní agenti, protože nemají jen reagovat na změny prostředí, ale měli by také být schopni *iniciovat* akce. Jednou z navržených architektur deliberativních agentů je takzvaný model přesvědčení–přání–záměrů (BDI) agenta:

* **Přesvědčení** tvoří soubor znalostí o prostředí agenta. Mohou být uspořádána jako znalostní báze nebo soubor pravidel, která může agent použít v konkrétní situaci v prostředí.
* **Přání** určují, co chce agent dělat, tedy jeho cíle. Cílem výše uvedeného osobního asistenta je například naplánovat cestu, kterou jeho uživatel schválí, zatímco cílem hotelového agenta je maximalizovat zisk.
* **Záměry** jsou konkrétní činnosti, které agent plánuje vykonat, aby dosáhl svých cílů. Činnosti obvykle mění prostředí a vedou ke komunikaci s dalšími agenty.

Pro vytváření multiagentních systémů jsou k dispozici platformy, například [JADE](https://jade.tilab.com/). [Tento článek](https://arxiv.org/pdf/2007.08961) obsahuje přehled multiagentních platforem spolu se stručnou historií multiagentních systémů a různými scénáři jejich použití.

## Závěr

Multiagentní systémy mohou mít velmi různé podoby a lze je využít v mnoha různých aplikacích. 
Všechny se obvykle zaměřují na jednodušší chování jednotlivého agenta a složitějšího chování celého systému dosahují díky **synergickému efektu**.

## 🚀 Výzva

Přeneste poznatky z této lekce do praxe a zkuste navrhnout multiagentní systém, který dokáže vyřešit nějaký problém. Co by například musel multiagentní systém dělat, aby optimalizoval trasu školního autobusu? Jak by mohl fungovat v pekárně?

## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Opakování a samostudium

Prostudujte využití tohoto typu systémů v průmyslu. Vyberte si oblast, například výrobu nebo herní průmysl, a zjistěte, jak lze multiagentní systémy použít k řešení specifických problémů.

## [Úkol v NetLogu](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->