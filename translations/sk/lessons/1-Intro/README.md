# Úvod do AI

![Zhrnutie obsahu úvodu do AI v podobe čmáranice](../../../../translated_images/sk/ai-intro.bf28d1ac4235881c.webp)

> Sketchnote od [Tomomi Imura](https://twitter.com/girlie_mac)

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ai/quiz/1)

**Umelá inteligencia** (skrátene AI) je vzrušujúca vedecká disciplína, ktorá skúma, ako môžeme dosiahnuť, aby počítače prejavovali inteligentné správanie, napríklad vykonávali úlohy, v ktorých sú ľudia dobrí.

Pôvodne boli počítače vynájdené [Charlesom Babbageom](https://en.wikipedia.org/wiki/Charles_Babbage) na vykonávanie operácií s číslami podľa presne definovaného postupu – algoritmu. Moderné počítače, hoci sú výrazne pokročilejšie než pôvodný model navrhnutý v 19. storočí, stále fungujú na rovnakom princípe riadených výpočtov. Ak teda poznáme presnú postupnosť krokov potrebných na dosiahnutie cieľa, môžeme počítač naprogramovať, aby niečo vykonal.

![Fotografia osoby](../../../../translated_images/sk/dsh_age.d212a30d4e54fb5f.webp)

> Fotografia od [Vickie Soshnikovej](http://twitter.com/vickievalerie)

> ✅ Odhadnúť vek človeka z fotografie je ťažké vyjadriť ako úplný súbor výslovných pravidiel. Odhad môže byť nesprávny alebo skreslený, preto by sa nemal považovať za overený vek človeka.

---

Existujú však úlohy, pri ktorých je ťažké napísať úplný súbor pravidiel. Predstavte si odhadovanie veku človeka z fotografie. Namiesto ručne napísaných pravidiel sa počítač môže učiť z mnohých fotografií, ku ktorým je priradený správny vek. Tento prístup sa nazýva **strojové učenie**, a stretnete sa s ním neskôr v tejto lekcii. Jeho odhady môžu byť stále nepresné.

✅ Zamyslite sa nad úlohami, ktoré by ste mohli zveriť počítaču a pri ktorých by pomohla AI. Zvážte oblasti financií, medicíny a umenia – ako im dnes AI prospieva?

## Slabá AI verzus silná AI

Slabá AI | Silná AI
---------------------------------------|-------------------------------------
Slabá AI označuje systémy AI navrhnuté a trénované na konkrétnu úlohu alebo úzky súbor úloh.|Silná AI alebo všeobecná umelá inteligencia (AGI)označuje systémy AI s inteligenciou a porozumením na úrovni človeka.
Tieto systémy AI dokážu vykonávať úlohy, na ktoré boli vytvorené alebo trénované, často veľmi dobre, no samo osebe to nedokazuje všeobecnú inteligenciu na ľudskej úrovni.|Definície sa líšia, ale AGI vo všeobecnosti označuje schopnosť učiť sa a vykonávať širokú škálu intelektuálnych úloh. Vedomie je samostatná, diskutovaná otázka, nie všeobecne uznávaná požiadavka.
Medzi príklady slabej AI patria virtuálni asistenti, ako sú Siri či Alexa, odporúčacie algoritmy používané streamovacími službami a chatboty navrhnuté na konkrétne úlohy zákazníckeho servisu.|Dosiahnutie silnej AI je dlhodobým cieľom výskumu AI a vyžadovalo by vývoj systémov AI, ktoré dokážu uvažovať, učiť sa, rozumieť a prispôsobovať sa širokej škále úloh a kontextov.
Slabá AI je vysoko špecializovaná a nemá kognitívne schopnosti podobné ľudským ani všeobecné schopnosti riešiť problémy nad rámec svojej úzkej oblasti.|Silná AI je v súčasnosti teoretický koncept a žiadny systém AI nedosiahol túto úroveň všeobecnej inteligencie.

Ďalšie informácie nájdete v článku **[Všeobecná umelá inteligencia](https://en.wikipedia.org/wiki/Artificial_general_intelligence)** (AGI).
## Definícia inteligencie a Turingov test

Jedným z problémov pri práci s pojmom **[inteligencia](https://en.wikipedia.org/wiki/Intelligence)** je, že neexistuje jeho jasná definícia. Možno tvrdiť, že inteligencia súvisí s **abstraktným myslením**, alebo so **sebauvedomením**, no nedokážeme ju presne definovať.

![Fotografia mačky](../../../../translated_images/sk/photo-cat.8c8e8fb760ffe457.webp)

> [Fotografia](https://unsplash.com/photos/75715CVEJhI) od [Amber Kippovej](https://unsplash.com/@sadmax) z Unsplash

Ak chcete vidieť nejednoznačnosť pojmu *inteligencia*, skúste odpovedať na otázku: „Je mačka inteligentná?“ Rôzni ľudia zvyknú na túto otázku odpovedať rôzne, pretože neexistuje všeobecne prijatý test, ktorý by dokazoval, či je toto tvrdenie pravdivé. A ak si myslíte, že taký test existuje, skúste svoju mačku podrobiť IQ testu...

✅ Zamyslite sa na chvíľu nad tým, ako definujete inteligenciu. Je inteligentná vrana, ktorá dokáže vyriešiť bludisko a dostať sa k potrave? Je inteligentné dieťa?

---

Pri diskusii o AGI výskumníci zvažujú, ako hodnotiť schopnosti systému. [Alan Turing](https://en.wikipedia.org/wiki/Alan_Turing) navrhol napodobňovaciu hru, dnes bežne nazývanú **[Turingov test](https://en.wikipedia.org/wiki/Turing_test)**. V jednej z jeho podôb sa ľudský hodnotiteľ prostredníctvom textovej konverzácie pokúša rozlíšiť počítač od človeka. Výsledok meria výkon v danom kontexte; sám osebe však nedokazuje všeobecnú inteligenciu ani vedomie.

> Chatbot s názvom [Eugene Goostman](https://en.wikipedia.org/wiki/Eugene_Goostman), vytvorený v Petrohrade, sa v roku 2014 priblížil k úspešnému absolvovaniu Turingovho testu vďaka šikovnému triku s osobnosťou. Vopred oznámil, že je trinásťročný ukrajinský chlapec, čo malo vysvetliť nedostatok vedomostí a niektoré nezrovnalosti v texte. Po päťminútovom rozhovore presvedčil 30 % hodnotiteľov, že je človek. Išlo o mieru úspešnosti, ktorú podľa Turinga mal stroj dosiahnuť do roku 2000. Treba však pochopiť, že to neznamená, že sme vytvorili inteligentný systém alebo že počítačový systém oklamal ľudského vyšetrovateľa – systém neoklamal ľudí, ale tvorcovia bota!

✅ Oklamal vás niekedy chatbot a vy ste si mysleli, že sa rozprávate s človekom? Ako vás presvedčil?

## Rôzne prístupy k AI

Ak chceme, aby sa počítač správal ako človek, musíme nejako v počítači modelovať spôsob nášho myslenia. Preto sa musíme pokúsiť pochopiť, čo robí človeka inteligentným.

> Aby sme dokázali naprogramovať inteligenciu do stroja, musíme pochopiť, ako fungujú naše vlastné rozhodovacie procesy. Pri troche sebapozorovania si uvedomíte, že niektoré procesy prebiehajú podvedome – napríklad dokážeme bez rozmýšľania rozoznať mačku od psa – zatiaľ čo iné zahŕňajú uvažovanie.

K tomuto problému možno pristupovať dvoma spôsobmi:

Prístup zhora nadol (Symbolické uvažovanie) | Prístup zdola nahor (Neurónové siete)
---------------------------------------|-------------------------------------
Prístup zhora nadol modeluje spôsob, akým človek uvažuje pri riešení problému. Zahŕňa získavanie **poznatkov** od človeka a ich reprezentáciu v podobe čitateľnej pre počítač. Musíme tiež vytvoriť spôsob, ako modelovať **uvažovanie** v počítači. | Prístup zdola nahor modeluje štruktúru ľudského mozgu, ktorý pozostáva z obrovského množstva jednoduchých jednotiek nazývaných **neuróny**. Každý neurón funguje ako vážený priemer svojich vstupov a sieť neurónov môžeme trénovať na riešenie užitočných problémov tým, že jej poskytneme **tréningové údaje**.

Existujú aj ďalšie možné prístupy k inteligencii:

* Prístup založený na **emergencii**, **synergický** alebo **multiagentový prístup** vychádza z toho, že z interakcie veľkého množstva jednoduchých agentov môže vzniknúť komplexné inteligentné správanie. Podľa [evolučnej kybernetiky](https://en.wikipedia.org/wiki/Global_brain#Evolutionary_cybernetics)môže inteligencia *vzniknúť* z jednoduchšieho, reaktívneho správania v procese *metasystémového prechodu*.

* Evolučný prístup **alebo**, genetický algoritmus **je** optimalizačný proces založený na princípoch evolúcie.

Tieto prístupy si rozoberieme neskôr v kurze, no teraz sa zameriame na dva hlavné smery: zhora nadol a zdola nahor.

### Prístup zhora nadol

Pri **prístupe zhora nadol**, sa pokúšame modelovať naše uvažovanie. Keďže pri uvažovaní dokážeme sledovať svoje myšlienky, môžeme sa pokúsiť tento proces formalizovať a naprogramovať ho v počítači. Tento prístup sa nazýva **symbolické uvažovanie**.

Ľudia zvyknú mať v hlave pravidlá, ktoré usmerňujú ich rozhodovanie. Keď napríklad lekár diagnostikuje pacienta, môže zistiť, že má horúčku, a usúdiť, že v jeho tele môže prebiehať zápal. Uplatnením rozsiahleho súboru pravidiel na konkrétny problém môže lekár dospieť ku konečnej diagnóze.

Tento prístup vo veľkej miere závisí od **reprezentácie znalostí** a **uvažovania**. Získavanie poznatkov od ľudského experta môže byť náročné, pretože ľudia nedokážu vždy vysvetliť každý krok svojho rozhodovania. Pri úlohách, ako je odhadovanie veku z fotografie, môže byť obzvlášť ťažké napísať úplný a spoľahlivý súbor pravidiel.

### Prístup zdola nahor

Prípadne môžeme skúsiť modelovať najjednoduchšie prvky nášho mozgu – neuróny. Môžeme vytvoriť takzvanú **umelú neurónovú sieť** v počítači a potom ju učiť riešiť problémy tak, že jej budeme dávať príklady. Tento proces sa podobá tomu, ako sa novorodenec pozorovaním učí o svojom okolí.

✅ Zistite si niečo o tom, ako sa učia bábätká. Aké sú základné prvky mozgu dieťaťa?

> | A čo ML?         |      |
> |--------------|-----------|
> | Časť umelej inteligencie, ktorá využíva učenie počítača na riešenie problému na základe určitých údajov, sa nazýva **strojové učenie**. Klasickému strojovému učeniu sa v tomto kurze venovať nebudeme – odkazujeme vás na samostatný kurz [Strojové učenie pre začiatočníkov](http://aka.ms/ml-beginners) . |   ![ML pre začiatočníkov](../../../../translated_images/sk/ml-for-beginners.9e4fed176fd5817d.webp)    |

## Stručná história AI

Umelá inteligencia sa ako odbor začala rozvíjať v polovici 20. storočia. Spočiatku prevládal prístup založený na symbolickom uvažovaní, ktorý priniesol niekoľko významných úspechov, napríklad expertné systémy – počítačové programy schopné vystupovať ako experti v niektorých úzko vymedzených problémových oblastiach. Čoskoro sa však ukázalo, že takýto prístup sa nedá dobre škálovať. Získavanie poznatkov od experta, ich reprezentácia v počítači a udržiavanie aktuálnej znalostnej bázy sa ukázali ako veľmi zložité a v mnohých prípadoch príliš nákladné na praktické využitie. To viedlo k takzvanej [AI zime](https://en.wikipedia.org/wiki/AI_winter) v 70. rokoch.

<img alt="Brief History of AI" src="../../../../translated_images/sk/history-of-ai.7e83efa70b537f5a.webp" width="70%"/>

> Obrázok od [Dmitryho Soshnikova](http://soshnikov.com)

Postupom času sa výpočtové zdroje zlacnili a sprístupnilo sa viac údajov, takže prístupy založené na neurónových sieťach začali dosahovať skvelé výsledky v porovnaní s ľuďmi v mnohých oblastiach, napríklad v počítačovom videní či rozpoznávaní reči. V poslednom desaťročí sa pojem umelá inteligencia používa prevažne ako synonymum neurónových sietí, pretože väčšina úspechov AI, o ktorých počúvame, je založená práve na nich.

Zmenu prístupov môžeme pozorovať napríklad pri tvorbe počítačového programu na hranie šachu:

* Prvé šachové programy boli založené na prehľadávaní – program sa výslovne pokúšal odhadnúť možné ťahy súpera na určitý počet nasledujúcich ťahov a na základe najlepšej pozície dosiahnuteľnej za niekoľko ťahov vybral optimálny ťah. To viedlo k vývoju takzvaného algoritmu prehľadávania [s alfa-beta orezávaním](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning) .
* Stratégie prehľadávania fungujú dobre ku koncu hry, keď je priestor možných ťahov obmedzený ich malým počtom. Na začiatku hry je však tento priestor obrovský a algoritmus možno vylepšiť učením sa z existujúcich partií medzi ľudskými hráčmi. V neskorších experimentoch sa použilo takzvané [uvažovanie založené na prípadoch](https://en.wikipedia.org/wiki/Case-based_reasoning), pri ktorom program v znalostnej báze hľadal prípady veľmi podobné aktuálnej pozícii v hre.
* Moderné programy, ktoré porážajú ľudských hráčov, sú založené na neurónových sieťach a [posilňovanom učení](https://en.wikipedia.org/wiki/Reinforcement_learning), pri ktorom sa programy učia hrať tak, že dlhodobo hrajú samy proti sebe a učia sa z vlastných chýb – podobne ako ľudia pri učení sa šachu. Počítačový program však dokáže odohrať oveľa viac partií za oveľa kratší čas, a preto sa môže učiť oveľa rýchlejšie.

✅ Zistite si niečo o ďalších hrách, v ktorých AI súťažila.

Podobne môžeme sledovať aj to, ako sa menil prístup k tvorbe „hovoriacich programov“ (ktoré by mohli prejsť Turingovým testom) :

* Prvé programy tohto druhu, ako napríklad [Eliza](https://en.wikipedia.org/wiki/ELIZA), boli založené na veľmi jednoduchých gramatických pravidlách a preformulovaní vstupnej vety na otázku.
* Hlasoví asistenti, ako Siri či Alexa, sú hybridné systémy. Pomocou neurónových sietí prevádzajú reč na text a rozpoznávajú náš zámer, potom využívajú určité uvažovanie alebo výslovné algoritmy na vykonanie požadovaných úkonov. Produkty v tejto oblasti sa rýchlo menia: Microsoft ukončil podporu Cortany v rokoch 2023 a 2024 a Google začal v septembri 2026 na telefónoch nahrádzať Google Assistant službou Gemini.
* Moderné veľké jazykové modely dokážu vytvárať dialógy na mnohé témy. Aplikácie ich môžu kombinovať s nástrojmi alebo inými komponentmi, no ich plynulé odpovede môžu byť aj nesprávne.

<img alt="the Turing test's evolution" src="../../../../translated_images/sk/turing-test-evol.4184696701293ead.webp" width="70%"/>

> Obrázok od Dmitryho Soshnikova, [fotografia](https://unsplash.com/photos/r8LmVbUKgns) od [Mariny Abrosimovej](https://unsplash.com/@abrosimova_marina_foto), Unsplash

## Nedávny výskum AI

Obrovský nedávny rozmach výskumu neurónových sietí sa začal približne v roku 2010, keď sa sprístupnili veľké verejné súbory údajov. Obrovská zbierka obrázkov s názvom [ImageNet](https://en.wikipedia.org/wiki/ImageNet), ktorá obsahuje približne 14 miliónov anotovaných obrázkov, dala vzniknúť súťaži [ImageNet Large Scale Visual Recognition Challenge](https://image-net.org/challenges/LSVRC/).

![Presnosť ILSVRC](../../../../lessons/1-Intro/images/ilsvrc.gif)

> Obrázok od [Dmitryho Soshnikova](http://soshnikov.com)

V roku 2012 [AlexNet](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) účinnosť hlbokých [konvolučných neurónových sietí](../4-ComputerVision/07-ConvNets/README.md) pri klasifikácii obrázkov v súbore ImageNet. Konvolučné neurónové siete sa na klasifikáciu obrázkov používali aj pred rokom 2012. V roku 2015 architektúra ResNet dosiahla ďalšie zlepšenie v benchmarku klasifikácie ImageNet ([článok o ResNet](https://doi.org/10.1109/CVPR.2016.90)).

Odvtedy neurónové siete dosahovali veľmi dobré výsledky v mnohých úlohách:

---

Rok | Uvádzané porovnania s ľuďmi v benchmarkoch
-----|--------
2015 | [Klasifikácia obrázkov](https://doi.org/10.1109/ICCV.2015.123)
2016 | [Rozpoznávanie hovorenej reči v konverzáciách](https://arxiv.org/abs/1610.05256)
2018 | [Automatický strojový preklad](https://arxiv.org/abs/1803.05567) (z čínštiny do angličtiny)
2020 | [Tvorba popisov obrázkov](https://arxiv.org/abs/2009.13682)

Tieto porovnania sa týkajú konkrétnych súborov údajov, metód hodnotenia a úloh; neznamenajú, že systém sa vyrovná ľudským schopnostiam vo všetkých situáciách.

Veľké jazykové modely, ako napríklad BERT a GPT, sa trénujú na rozsiahlych textových súboroch a možno ich prispôsobiť konkrétnejším úlohám. Ich výstupy treba vyhodnocovať, najmä keď môžu chyby spôsobiť škodu. Viac sa o tom dozvieme v téme [Spracovanie prirodzeného jazyka](../5-NLP/README.md) neskôr v tomto kurze.

## 🚀 Výzva

Preskúmajte internet a zistite, kde sa podľa vás umelá inteligencia využíva najefektívnejšie. Je to v mapovej aplikácii, službe na prevod reči na text alebo vo videohre? Zistite, ako bol daný systém vytvorený.

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ai/quiz/2)

## Opakovanie a samostatné štúdium

Zopakujte si históriu umelej inteligencie a strojového učenia prečítaním [tejto lekcie](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/2-history-of-ML). Vyberte si prvok zo sketchnote na začiatku tejto alebo predchádzajúcej lekcie a podrobnejšie si o ňom zistite viac, aby ste porozumeli kultúrnemu kontextu, ktorý ovplyvnil jeho vývoj.

**Zadanie**: [Game Jam](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->