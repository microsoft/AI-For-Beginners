# Multiagentné systémy

Jedným z možných spôsobov dosiahnutia inteligencie je takzvaný **emergentný** (alebo **synergický**) prístup, ktorý vychádza zo skutočnosti, že kombinované správanie mnohých relatívne jednoduchých agentov môže viesť k celkovo zložitejšiemu (alebo inteligentnému) správaniu systému ako celku. Teoreticky to vychádza z princípov [kolektívnej inteligencie](https://en.wikipedia.org/wiki/Collective_intelligence), [emergentizmu](https://en.wikipedia.org/wiki/Emergentism) a [evolučnej kybernetiky](https://en.wikipedia.org/wiki/Global_brain), podľa ktorých systémy na vyššej úrovni získavajú istú pridanú hodnotu, keď sú vhodne skombinované zo systémov na nižšej úrovni (takzvaného *princípu metasystémového prechodu*).

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Smer **multiagentných systémov** sa v umelej inteligencii objavil v 90. rokoch ako reakcia na rozvoj internetu a distribuovaných systémov. Jedna z klasických učebníc umelej inteligencie, [Artificial Intelligence: A Modern Approach](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), sa na klasickú umelú inteligenciu pozerá z hľadiska multiagentných systémov.

Ústredným pojmom multiagentného prístupu je **agent** – entita, ktorá žije v nejakom **prostredí**, ktoré môže vnímať a na ktoré môže pôsobiť. Ide o veľmi širokú definíciu a existuje mnoho rôznych typov a klasifikácií agentov:

* Podľa schopnosti uvažovať:
   - **Reaktívni** agenti majú zvyčajne jednoduché správanie typu požiadavka–odpoveď
   - **Deliberatívni** agenti využívajú určitý druh logického uvažovania a/alebo plánovacích schopností
* Podľa miesta, kde agent vykonáva svoj kód:
   - **Statickí** agenti pracujú na vyhradenom sieťovom uzle
   - **Mobilní** agenti môžu presúvať svoj kód medzi sieťovými uzlami
* Podľa správania:
   - **Pasívni agenti** nemajú konkrétne ciele. Môžu reagovať na vonkajšie podnety, ale sami nezačínajú žiadne činnosti. 
   - **Aktívni agenti** majú ciele, o ktoré sa usilujú
   - **Kognitívni agenti** zahŕňajú zložité plánovanie a uvažovanie

Multiagentné systémy sa v súčasnosti používajú v mnohých aplikáciách:

* V hrách využívajú mnohé nehráčske postavy určitý druh umelej inteligencie a možno ich považovať za inteligentných agentov
* Pri tvorbe videa sa vykresľovanie zložitých 3D scén s davmi zvyčajne realizuje pomocou multiagentnej simulácie
* Pri modelovaní systémov sa multiagentný prístup používa na simuláciu správania zložitého modelu. Úspešne sa napríklad použil na predpovedanie šírenia ochorenia COVID-19 po celom svete. Podobný prístup možno využiť na modelovanie dopravy v meste a na sledovanie jej reakcie na zmeny dopravných pravidiel.
* V zložitých automatizačných systémoch môže každé zariadenie fungovať ako nezávislý agent, vďaka čomu je celý systém menej monolitický a odolnejší.

Nebudeme sa podrobne venovať multiagentným systémom, ale pozrime sa na jeden príklad **multiagentného modelovania**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) je prostredie na multiagentné modelovanie založené na upravenej verzii programovacieho jazyka [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) . Tento jazyk bol vytvorený na výučbu programovacích konceptov detí a umožňuje ovládať agenta nazývaného **korytnačka**, , ktorý sa môže pohybovať a zanechávať za sebou stopu. Vďaka tomu možno vytvárať zložité geometrické útvary, čo predstavuje veľmi názorný spôsob pochopenia správania agenta.

V NetLogo môžeme pomocou príkazu `create-turtles` vytvoriť mnoho korytnačiek. Potom môžeme všetkým korytnačkám prikázať, aby vykonali nejaké činnosti (v nasledujúcom príklade sa každá korytnačka posunie o 10 krokov dopredu):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Samozrejme, nie je zaujímavé, keď všetky korytnačky robia to isté, preto ich môžeme rozdeliť do `ask` skupín, napríklad na tie, ktoré sa nachádzajú v blízkosti určitého bodu. Pomocou príkazu *plemená* môžeme tiež vytvárať korytnačky rôznych `breed [cats cat]` . Tu `cat` je názov plemena a musíme uviesť jeho jednotné aj množné číslo, pretože rôzne príkazy používajú kvôli prehľadnosti rôzne tvary.

> ✅ Samotný jazyk NetLogo sa učiť nebudeme – ak sa o ňom chcete dozvedieť viac, navštívte skvelý zdroj [Interaktívny slovník NetLogo pre začiatočníkov](https://ccl.northwestern.edu/netlogo/bind/) .

Môžete si [stiahnuť](https://ccl.northwestern.edu/netlogo/download.shtml) a nainštalovať NetLogo a vyskúšať si ho.

### Knižnica modelov

Skvelou vlastnosťou NetLogo je, že obsahuje knižnicu funkčných modelov, ktoré si môžete vyskúšať. Prejdite do ponuky **File &rightarrow; Models Library**, a budete si môcť vybrať z mnohých kategórií modelov.

<img alt="NetLogo Models Library" src="../../../../../translated_images/sk/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Snímka obrazovky knižnice modelov od Dmitryho Soshnikova

Môžete otvoriť jeden z modelov, napríklad **Biology &rightarrow; Flocking**.

### Hlavné princípy

Po otvorení modelu sa zobrazí hlavná obrazovka NetLogo. Tu je príklad modelu, ktorý opisuje populáciu vlkov a oviec pri obmedzených zdrojoch (trávy).

![Hlavná obrazovka NetLogo](../../../../../translated_images/sk/NetLogo-Main.32653711ec1a01b3.webp)

> Snímka obrazovky od Dmitryho Soshnikova

Na tejto obrazovke vidíte:

* časť **Interface** , ktorá obsahuje:
  - Hlavné pole, v ktorom žijú všetci agenti
  - Rôzne ovládacie prvky: tlačidlá, posuvníky atď.
  - Grafy, ktoré môžete použiť na zobrazenie parametrov simulácie
* kartu **Code** , ktorá obsahuje editor, do ktorého môžete písať programy v jazyku NetLogo

Vo väčšine prípadov bude rozhranie obsahovať tlačidlo **Setup** , ktoré inicializuje stav simulácie, a tlačidlo **Go** , ktoré spustí vykonávanie. Obsluhujú ich príslušné obslužné funkcie v kóde, ktoré vyzerajú takto:

```netlogo
to go
...
end
```

Svet NetLogo pozostáva z nasledujúcich objektov:

* **Agenti** (korytnačky) , ktoré sa môžu pohybovať po poli a niečo robiť. Agentom zadávate príkazy pomocou `ask turtles [...]` syntaxe a kód v zátvorkách vykonajú všetci agenti v *režime korytnačky*.
* **Políčka** sú štvorcové oblasti poľa, na ktorých žijú agenti. Môžete odkazovať na všetkých agentov na tom istom políčku alebo meniť farby políčok a niektoré ďalšie vlastnosti. Môžete tiež použiť príkaz `ask patches` na vykonanie nejakej činnosti.
* **Pozorovateľ** je jedinečný agent, ktorý ovláda svet. Všetky obslužné funkcie tlačidiel sa vykonávajú v *režime pozorovateľa*.

> **Poznámka:** V NetLogo príkaz `ask` zadáva pokyny každému agentovi v skupine (napríklad všetkým korytnačkám) postupne, v náhodnom poradí, nie všetkým naraz. Poradie môže ovplyvniť výsledky (pozrite si [programovaciu príručku NetLogo](https://docs.netlogo.org/programming.html#ask)). Aj napriek tomu stačí napísať trochu kódu pre jednotlivých agentov, aby sa v simulácii vytvorilo zložité správanie celého systému.

### Flocking

Ako príklad správania viacerých agentov sa pozrime na jav **[Flocking](https://en.wikipedia.org/wiki/Flocking_(behavior))**. . Ide o zložitý vzorec správania, ktorý veľmi pripomína spôsob, akým lietajú kŕdle vtákov. Keď ich pozorujete, môžete si pomyslieť, že sa riadia nejakým kolektívnym algoritmom alebo že majú istú formu *kolektívnej inteligencie*. Toto zložité správanie však vzniká vtedy, keď každý jednotlivý agent (v tomto prípade *vták*) pozoruje iba niekoľko ďalších agentov vo svojej blízkosti a riadi sa tromi jednoduchými pravidlami:

* **Zosúladenie smeru** – smeruje k priemernému smeru pohybu susedných agentov
* **Súdržnosť** – snaží sa smerovať k priemernej polohe susedov (*príťažlivosť na veľkú vzdialenosť*)
* **Rozostup** – keď sa príliš priblíži k ostatným vtákom, snaží sa vzdialiť (*odpudzovanie na krátku vzdialenosť*)

Môžete spustiť príklad správania kŕdľa a pozorovať ho. Môžete tiež upraviť parametre, napríklad *stupeň rozostupu*, alebo *rozsah videnia*, , ktorý určuje, ako ďaleko každý vták dovidí. Ak znížite rozsah videnia na 0, všetky vtáky oslepnú a správanie kŕdľa sa zastaví. Ak znížite rozostup na 0, všetky vtáky sa zhromaždia v jednej priamke.

> ✅ Prepnite na kartu **Code** a pozrite sa, kde sú v kóde implementované tri pravidlá správania kŕdľa: (zosúladenie smeru, súdržnosť a rozostup) . Všimnite si, že odkazujeme iba na agentov, ktorí sú v zornom poli.

### Ďalšie modely na vyskúšanie

Môžete experimentovať s niekoľkými ďalšími zaujímavými modelmi:

* **Umenie &rightarrow; Ohňostroj** ukazuje, ako možno ohňostroj považovať za kolektívne správanie jednotlivých prúdov iskier
* **Spoločenské vedy &rightarrow; Základná doprava** a **Spoločenské vedy &rightarrow; Doprava v mriežke** predstavujú model mestskej dopravy v jednorozmernej a dvojrozmernej mriežke, so semaformi aj bez nich. Každé auto v simulácii sa riadi nasledujúcimi pravidlami:
   - Ak je priestor pred ním voľný, zrýchľuje (až po určitú maximálnu rýchlosť)
   - Ak pred sebou zbadá prekážku, brzdí (a môžete nastaviť, ako ďaleko vodič dovidí)
* **Spoločenské vedy &rightarrow; Večierok** ukazuje, ako sa ľudia počas kokteilovej párty zoskupujú. Môžete nájsť kombináciu parametrov, ktorá vedie k najrýchlejšiemu nárastu šťastia skupiny.

Ako vidíte na týchto príkladoch, multiagentné simulácie môžu byť veľmi užitočným spôsobom, ako pochopiť správanie zložitého systému pozostávajúceho z jednotlivcov, ktorí sa riadia rovnakou alebo podobnou logikou. Možno ich použiť aj na ovládanie virtuálnych agentov, napríklad [NPC](https://en.wikipedia.org/wiki/NPC) v počítačových hrách alebo agentov v 3D animovaných svetoch.

## Deliberatívni agenti

Vyššie opísaní agenti sú veľmi jednoduchí a na zmeny prostredia reagujú pomocou určitého algoritmu. Ide teda o **reaktívnych agentov**. . Niekedy však agenti dokážu uvažovať a plánovať svoje činnosti; vtedy ich nazývame **deliberatívnymi**.

Hypotetickým príkladom je osobný agent, ktorého požiadame o naplánovanie cesty. Mohol by kontaktovať ďalších agentov, ktorých smie využívať, napríklad agentov leteckých spoločností a hotelov, zistiť dostupné lety a ceny hotelov a pokúsiť sa vyjednať výhodnú cenu. Pred rezerváciou alebo zaplatením čohokoľvek by mal plán ukázať svojmu majiteľovi a počkať na jeho výslovné schválenie. Jeho prístup a činnosti by mali byť obmedzené na to, čo si úloha vyžaduje.

Aby to agenti dokázali, musia **komunikovať**. . Na úspešnú komunikáciu potrebujú:

* Niektoré **štandardné jazyky na výmenu znalostí**, ako napríklad [Knowledge Interchange Format](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) a [Knowledge Query and Manipulation Language](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Tieto jazyky sú navrhnuté na základe [teórie rečových aktov](https://en.wikipedia.org/wiki/Speech_act).
* Tieto jazyky by mali zahŕňať aj niektoré **protokoly na vyjednávanie**, založené na rôznych **typoch aukcií**.
* Spoločnú **ontológiu** , ktorú budú používať, aby odkazovali na rovnaké pojmy a poznali ich sémantiku
* Spôsob, ako **zistiť** , čo dokážu jednotliví agenti, takisto na základe určitej ontológie

Deliberatívni agenti sú oveľa zložitejší než reaktívni, pretože nielen reagujú na zmeny prostredia, ale mali by byť schopní aj *iniciovať* činnosti. Jednou z navrhovaných architektúr deliberatívnych agentov je takzvaný agent Belief-Desire-Intention (BDI) :

* **Presvedčenia** tvoria súbor znalostí o prostredí agenta. Môžu byť usporiadané ako znalostná báza alebo súbor pravidiel, ktoré môže agent uplatniť v konkrétnej situácii v prostredí.
* **Túžby** určujú, čo chce agent robiť, teda jeho ciele. Cieľom vyššie uvedeného osobného asistenta je napríklad naplánovať cestu schválenú jeho majiteľom a cieľom hotelového agenta je maximalizovať zisk.
* **Zámery** sú konkrétne činnosti, ktorými agent plánuje dosiahnuť svoje ciele. Činnosti zvyčajne menia prostredie a vedú ku komunikácii s inými agentmi.

Na vytváranie multiagentných systémov sú dostupné niektoré platformy, napríklad [JADE](https://jade.tilab.com/). [Tento článok](https://arxiv.org/pdf/2007.08961) obsahuje prehľad multiagentných platforiem spolu so stručnou históriou multiagentných systémov a ich rôznych možností využitia.

## Záver

Multiagentné systémy môžu mať veľmi rôzne podoby a využívať sa v mnohých aplikáciách. 
Všetky sa zameriavajú na jednoduchšie správanie jednotlivých agentov a vďaka **synergickému efektu**.

## 🚀 Výzva

Preneste túto lekciu do praxe a skúste navrhnúť koncepciu multiagentného systému, ktorý dokáže vyriešiť nejaký problém. Čo by napríklad musel robiť multiagentný systém, aby optimalizoval trasu školského autobusu? Ako by mohol fungovať v pekárni?

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Opakovanie a samoštúdium

Preskúmajte využitie tohto typu systému v priemysle. Vyberte si oblasť, napríklad výrobu alebo odvetvie videohier, a zistite, ako možno pomocou multiagentných systémov riešiť špecifické problémy.

## [Zadanie k NetLogo](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->