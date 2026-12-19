# Úvod do AI

![Shrnutí obsahu úvodu do AI ve formě čmáranice](../../../../translated_images/cs/ai-intro.bf28d1ac4235881c.webp)

> Sketchnote od [Tomomi Imura](https://twitter.com/girlie_mac)

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ai/quiz/1)

**Umělá inteligence** (zkráceně AI,) je fascinující vědní obor, který zkoumá, jak můžeme přimět počítače k inteligentnímu chování, tedy například k tomu, aby dělaly věci, které lidé umějí dobře.

Původně byly počítače vynalezeny [Charlesem Babbagem](https://en.wikipedia.org/wiki/Charles_Babbage) k provádění operací s čísly podle přesně definovaného postupu – algoritmu. Moderní počítače, přestože jsou výrazně pokročilejší než původní model navržený v 19. století, stále vycházejí ze stejné myšlenky řízených výpočtů. Počítač tedy můžeme naprogramovat, aby něco udělal, pokud známe přesnou posloupnost kroků potřebných k dosažení cíle.

![Fotografie osoby](../../../../translated_images/cs/dsh_age.d212a30d4e54fb5f.webp)

> Fotografie od [Vickie Soshnikové](http://twitter.com/vickievalerie)

> ✅ Odhadnout věk člověka z fotografie je obtížné vyjádřit jako úplný soubor výslovných pravidel. Odhad může být chybný nebo zkreslený, proto by se neměl považovat za ověřený věk dané osoby.

---

Existují však úlohy, pro které je obtížné sepsat úplná pravidla. Představte si odhadování věku člověka z fotografie. Namísto ručně psaných pravidel se počítač může učit z mnoha fotografií, u nichž známe správný věk. Tento přístup se nazývá **strojové učení**, a setkáte se s ním později v této lekci. Jeho odhady mohou být stále nepřesné.

✅ Zamyslete se nad některými úlohami, které byste mohli přenechat počítači a při nichž by pomohla AI. Zvažte oblasti financí, medicíny a umění – jak těmto oblastem AI dnes prospívá?

## Slabá AI vs. silná AI

Slabá AI | Silná AI
---------------------------------------|-------------------------------------
Slabá AI označuje systémy AI navržené a natrénované pro konkrétní úlohu nebo úzkou skupinu úloh.|Silná AI neboli umělá obecná inteligence (AGI)označuje systémy AI s inteligencí a porozuměním na lidské úrovni.
Tyto systémy AI dokážou plnit úlohy, pro které byly vytvořeny nebo natrénovány, a často velmi dobře, samo o sobě to však nedokazuje obecnou inteligenci na lidské úrovni.|Definice se liší, ale AGI obecně označuje schopnost učit se a vykonávat širokou škálu intelektuálních úloh. Vědomí je samostatná a diskutovaná otázka, nikoli obecně uznávaný požadavek.
Mezi příklady slabé AI patří virtuální asistenti jako Siri nebo Alexa, algoritmy doporučování používané streamovacími službami a chatboti navržení pro konkrétní úlohy zákaznického servisu.|Dosažení silné AI je dlouhodobým cílem výzkumu AI a vyžadovalo by vývoj systémů AI schopných uvažovat, učit se, rozumět a přizpůsobovat se široké škále úloh a kontextů.
Slabá AI je vysoce specializovaná a nemá lidské kognitivní schopnosti ani obecné schopnosti řešit problémy mimo svou úzkou oblast.|Silná AI je v současnosti teoretický koncept a žádný systém AI této úrovně obecné inteligence nedosáhl.

Další informace najdete v článku **[Umělá obecná inteligence](https://en.wikipedia.org/wiki/Artificial_general_intelligence)** (AGI).
## Definice inteligence a Turingův test

Jedním z problémů při práci s pojmem **[inteligence](https://en.wikipedia.org/wiki/Intelligence)** je, že tento pojem nemá jasnou definici. Lze tvrdit, že inteligence souvisí s **abstraktním myšlením**, nebo se **sebeuvědoměním**, ale nedokážeme ji přesně definovat.

![Fotografie kočky](../../../../translated_images/cs/photo-cat.8c8e8fb760ffe457.webp)

> [Fotografie](https://unsplash.com/photos/75715CVEJhI) od [Amber Kipp](https://unsplash.com/@sadmax) z Unsplash

Chcete-li poznat nejednoznačnost pojmu *inteligence*, zkuste odpovědět na otázku: „Je kočka inteligentní?“ Různí lidé na tuto otázku obvykle odpovídají různě, protože neexistuje všeobecně uznávaný test, který by potvrdil, zda je toto tvrzení pravdivé. A pokud si myslíte, že existuje, zkuste svou kočku podrobit IQ testu…

✅ Zamyslete se na chvíli nad tím, jak definujete inteligenci. Je inteligentní vrána, která dokáže projít bludištěm a dostat se k potravě? Je inteligentní dítě?

---

Při diskusi o AGI výzkumníci zvažují, jak vyhodnotit schopnosti systému. [Alan Turing](https://en.wikipedia.org/wiki/Alan_Turing) navrhl napodobovací hru, dnes běžně nazývanou **[Turingův test](https://en.wikipedia.org/wiki/Turing_test)**. V jedné z jeho verzí se lidský hodnotitel pomocí textové konverzace snaží rozlišit počítač od člověka. Výsledek měří výkon v dané situaci; sám o sobě však nedokazuje obecnou inteligenci ani vědomí.

> Chatbot s názvem [Eugene Goostman](https://en.wikipedia.org/wiki/Eugene_Goostman), vyvinutý v Petrohradu, se v roce 2014 přiblížil úspěšnému složení Turingova testu díky chytrému triku s osobností. Hned na začátku se představil jako třináctiletý ukrajinský chlapec, což mělo vysvětlovat jeho nedostatek znalostí a některé nesrovnalosti v textu. Po pětiminutovém rozhovoru přesvědčil bot 30 % hodnotitelů, že je člověk; podle Turinga měla být takového výsledku schopna dosáhnout počítačová mašina do roku 2000. Je však třeba si uvědomit, že to neznamená, že jsme vytvořili inteligentní systém nebo že počítačový systém oklamal lidského tazatele – systém lidi neoklamal, to se podařilo spíše tvůrcům bota!

✅ Stalo se vám někdy, že vás chatbot oklamal a vy jste si mysleli, že mluvíte s člověkem? Jak vás přesvědčil?

## Různé přístupy k AI

Chceme-li, aby se počítač choval jako člověk, musíme nějakým způsobem v počítači modelovat náš způsob myšlení. Proto se musíme pokusit pochopit, co činí člověka inteligentním.

> Abychom mohli naprogramovat inteligenci do stroje, musíme pochopit, jak fungují naše vlastní rozhodovací procesy. Když se trochu zamyslíte nad vlastními myšlenkovými procesy, zjistíte, že některé probíhají podvědomě – například dokážeme bez přemýšlení rozlišit kočku od psa –, zatímco jiné zahrnují uvažování.

K tomuto problému lze přistupovat dvěma způsoby:

Přístup shora dolů (Symbolické uvažování) | Přístup zdola nahoru (Neuronové sítě)
---------------------------------------|-------------------------------------
Přístup shora dolů modeluje způsob, jakým člověk uvažuje při řešení problému. Zahrnuje získávání **znalostí** od člověka a jejich reprezentaci v podobě čitelné pro počítač. Musíme také vytvořit způsob, jak modelovat **uvažování** v počítači. | Přístup zdola nahoru modeluje strukturu lidského mozku, který tvoří obrovské množství jednoduchých jednotek zvaných **neurony**. Každý neuron funguje jako vážený průměr svých vstupů a síť neuronů můžeme natrénovat k řešení užitečných problémů tím, že jí poskytneme **trénovací data**.

Existují také další možné přístupy k inteligenci:

* Přístup založený na **emergenci**, **synergickém** nebo **multiagentním přístupu** vychází z toho, že složité inteligentní chování může vzniknout interakcí velkého počtu jednoduchých agentů. Podle [evoluční kybernetiky](https://en.wikipedia.org/wiki/Global_brain#Evolutionary_cybernetics)může inteligence *vzejít* z jednoduššího, reaktivního chování v procesu *metasystémového přechodu*.

* Evoluční **přístup**, neboli **genetický algoritmus** je optimalizační proces založený na principech evoluce.

K těmto přístupům se vrátíme později v kurzu, ale nyní se zaměříme na dva hlavní směry: přístup shora dolů a zdola nahoru.

### Přístup shora dolů

V rámci **přístupu shora dolů**, se snažíme modelovat naše uvažování. Protože můžeme sledovat vlastní myšlenky, když uvažujeme, můžeme se pokusit tento proces formalizovat a naprogramovat v počítači. Tomu se říká **symbolické uvažování**.

Lidé mívají v hlavě určitá pravidla, která řídí jejich rozhodování. Například lékař při diagnostice pacienta může zjistit, že má horečku, a usoudit, že v těle pravděpodobně probíhá nějaký zánět. Když lékař použije rozsáhlý soubor pravidel na konkrétní problém, může dospět ke konečné diagnóze.

Tento přístup se výrazně opírá o **reprezentaci znalostí** a **uvažování**. Získat znalosti od lidského odborníka může být obtížné, protože lidé nedokážou vždy vysvětlit každý krok svého rozhodování. U úloh, jako je odhadování věku z fotografie, může být sepsání úplného a spolehlivého souboru pravidel obzvlášť náročné.

### Přístup zdola nahoru

Případně můžeme zkusit modelovat nejjednodušší prvky našeho mozku – neurony. Můžeme v počítači sestavit takzvanou **umělou neuronovou síť** a pak se ji pokusit naučit řešit problémy tím, že jí budeme předkládat příklady. Tento proces se podobá tomu, jak se novorozené dítě učí o svém okolí prostřednictvím pozorování.

✅ Zjistěte si něco o tom, jak se učí děti. Jaké jsou základní prvky dětského mozku?

> | A co ML?         |      |
> |--------------|-----------|
> | Část umělé inteligence, která využívá počítačové učení k řešení problému na základě určitých dat, se nazývá **strojové učení**. Klasické strojové učení v tomto kurzu probírat nebudeme – odkazujeme vás na samostatný studijní program [Strojové učení pro začátečníky](http://aka.ms/ml-beginners) . |   ![ML pro začátečníky](../../../../translated_images/cs/ml-for-beginners.9e4fed176fd5817d.webp)    |

## Stručná historie AI

Umělá inteligence se jako obor začala rozvíjet v polovině 20. století. Zpočátku převládal přístup založený na symbolickém uvažování, který přinesl řadu významných úspěchů, například expertní systémy – počítačové programy schopné jednat jako odborník v některých omezených problémových oblastech. Brzy se však ukázalo, že tento přístup nelze dobře škálovat. Získávání znalostí od odborníka, jejich reprezentace v počítači a udržování znalostní báze v aktuálním stavu se ukázaly jako velmi složité a v mnoha případech příliš nákladné na praktické využití. To vedlo k takzvané [zimě AI](https://en.wikipedia.org/wiki/AI_winter) v 70. letech.

<img alt="Brief History of AI" src="../../../../translated_images/cs/history-of-ai.7e83efa70b537f5a.webp" width="70%"/>

> Obrázek od [Dmitryho Soshnikova](http://soshnikov.com)

Postupem času zlevnil výpočetní výkon a zpřístupnilo se více dat, takže přístupy založené na neuronových sítích začaly dosahovat skvělých výsledků a v mnoha oblastech, například v počítačovém vidění nebo rozpoznávání řeči, konkurovat lidem. V posledním desetiletí se pojem umělá inteligence používá převážně jako synonymum pro neuronové sítě, protože většina úspěchů AI, o kterých slýcháme, je založena právě na nich.

Vývoj těchto přístupů můžeme pozorovat například na tvorbě počítačového programu pro hraní šachů:

* První šachové programy byly založeny na prohledávání – program se výslovně snažil odhadnout možné tahy soupeře pro několik následujících tahů a na základě nejlepší dosažitelné pozice vybral optimální tah. To vedlo k vývoji takzvaného algoritmu [prořezávání alfa-beta](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning) prohledávání.
* Strategie prohledávání fungují dobře ke konci hry, kdy je prostor možností omezen malým počtem možných tahů. Na začátku hry je však tento prostor obrovský a algoritmus lze vylepšit učením z existujících partií mezi lidskými hráči. V následných experimentech se používalo takzvané [uvažování založené na případech](https://en.wikipedia.org/wiki/Case-based_reasoning), při němž program v znalostní bázi hledal situace velmi podobné aktuální pozici ve hře.
* Moderní programy, které vítězí nad lidskými hráči, jsou založeny na neuronových sítích a [posilovaném učení](https://en.wikipedia.org/wiki/Reinforcement_learning), kdy se programy učí hrát tím, že dlouho hrají samy proti sobě a učí se z vlastních chyb – podobně jako lidé při učení šachu. Počítačový program však může odehrát mnohem více partií za mnohem kratší dobu, a učit se tak mnohem rychleji.

✅ Zjistěte si něco o dalších hrách, které hrála AI.

Podobně můžeme sledovat, jak se měnil přístup k tvorbě „mluvících programů“, (které by mohly projít Turingovým testem) :

* První programy tohoto typu, například [Eliza](https://en.wikipedia.org/wiki/ELIZA), vycházely z velmi jednoduchých gramatických pravidel a přeformulovávaly vstupní větu na otázku.
* Hlasoví asistenti jako Siri nebo Alexa jsou hybridní systémy. Pomocí neuronových sítí převádějí řeč na text a rozpoznávají, co máme na mysli, a poté využívají určité uvažování nebo výslovné algoritmy k provedení požadovaných akcí. Produkty v této oblasti se rychle mění: Microsoft ukončil provoz Cortany v letech 2023 a 2024 a Google začal v září 2026 na telefonech nahrazovat Google Assistant službou Gemini.
* Moderní velké jazykové modely dokážou vytvářet dialogy na mnoho témat. Aplikace je mohou kombinovat s nástroji či jinými komponentami, přičemž jejich plynulé odpovědi mohou být stále nesprávné.

<img alt="the Turing test's evolution" src="../../../../translated_images/cs/turing-test-evol.4184696701293ead.webp" width="70%"/>

> Obrázek od Dmitryho Soshnikova, [fotografie](https://unsplash.com/photos/r8LmVbUKgns) od [Mariny Abrosimové](https://unsplash.com/@abrosimova_marina_foto), Unsplash

## Nedávný výzkum AI

Obrovský nedávný rozmach výzkumu neuronových sítí začal kolem roku 2010, kdy se zpřístupnily velké veřejné datové sady. Obrovská kolekce obrázků nazvaná [ImageNet](https://en.wikipedia.org/wiki/ImageNet), která obsahuje přibližně 14 milionů anotovaných obrázků, dala vzniknout soutěži [ImageNet Large Scale Visual Recognition Challenge](https://image-net.org/challenges/LSVRC/).

![přesnost ILSVRC](../../../../lessons/1-Intro/images/ilsvrc.gif)

> Obrázek od [Dmitry Soshnikov](http://soshnikov.com)

V roce 2012 [AlexNet](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) prokázal účinnost hlubokých [konvolučních neuronových sítí](../4-ComputerVision/07-ConvNets/README.md) při klasifikaci na ImageNetu. Konvoluční neuronové sítě se používaly ke klasifikaci obrázků již před rokem 2012. V roce 2015 architektura ResNet dosáhla dalšího zlepšení v benchmarku klasifikace ImageNet ([článek o ResNetu](https://doi.org/10.1109/CVPR.2016.90)).

Od té doby neuronové sítě vykazují velmi úspěšné výsledky v mnoha úlohách:

---

Rok | Uváděná srovnání výkonu s lidmi
-----|--------
2015 | [Klasifikace obrázků](https://doi.org/10.1109/ICCV.2015.123)
2016 | [Rozpoznávání řeči v konverzaci](https://arxiv.org/abs/1610.05256)
2018 | [Automatický strojový překlad](https://arxiv.org/abs/1803.05567) (z čínštiny do angličtiny)
2020 | [Popisování obrázků](https://arxiv.org/abs/2009.13682)

Tato srovnání se týkají konkrétních datových sad, metod vyhodnocování a úloh; neznamenají, že systém dosahuje lidských schopností ve všech situacích.

Velké jazykové modely, jako jsou BERT a GPT, se trénují na rozsáhlých textových korpusech a lze je přizpůsobit konkrétnějším úlohám. Jejich výstupy je třeba vyhodnocovat, zejména pokud mohou chyby způsobit škodu. Více se o [zpracování přirozeného jazyka](../5-NLP/README.md) dozvíme později v tomto kurzu.

## 🚀 Výzva

Prozkoumejte internet a zjistěte, kde se podle vás umělá inteligence využívá nejefektivněji. Je to v mapovací aplikaci, nějaké službě převodu řeči na text, nebo ve videohře? Zjistěte, jak byl systém vytvořen.

## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ai/quiz/2)

## Opakování a samostudium

Zopakujte si historii AI a ML přečtením [této lekce](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/2-history-of-ML). Vyberte si jeden prvek ze sketchnotu na začátku této lekce nebo této lekce a prozkoumejte jej podrobněji, abyste porozuměli kulturnímu kontextu, který ovlivnil jeho vývoj.

**Zadání**: [Game Jam](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->