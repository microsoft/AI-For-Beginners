# Etická a zodpovědná AI

Tento kurz jste téměř dokončili a doufám, že už jasně vidíte, že AI je založená na řadě formálních matematických metod, které nám umožňují hledat vztahy v datech a trénovat modely tak, aby napodobovaly některé aspekty lidského chování. V této historické chvíli považujeme AI za velmi mocný nástroj k odhalování vzorců v datech a k jejich využití při řešení nových problémů.

## [Kvíz před přednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

Ve sci-fi však často vídáme příběhy, ve kterých AI představuje nebezpečí pro lidstvo. Tyto příběhy se obvykle soustředí na nějakou vzpouru AI, kdy se AI rozhodne postavit lidem. To předpokládá, že AI má nějaké emoce nebo může činit rozhodnutí, která její vývojáři nepředvídali.

Skutečná rizika jsou běžnější. Mnoho modelů v tomto kurzu používá k učení vzorců numerické výpočty, zatímco jiné systémy AI používají symbolická pravidla. Oba typy mohou způsobit škodu v důsledku zneužití, chyb nebo návrhových rozhodnutí, i když nikdo škodu nezamýšlí.

## Zásady zodpovědné AI

Abychom předešli neúmyslnému či úmyslnému zneužití AI, uvádí Microsoft důležité [zásady zodpovědné AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste). Je jich šest:

* **Spravedlnost**: Systémy AI by měly se všemi lidmi zacházet spravedlivě. Model pro nábor zaměstnanců natrénovaný na dřívějších rozhodnutích o náboru může opakovat dřívější diskriminaci. Prověřte trénovací data i výsledky u různých skupin lidí a zapojte ty, kterých se to týká. Samotné vyvážení dat nezaručuje spravedlivý systém.
* **Spolehlivost a bezpečnost**: Systémy AI by měly fungovat spolehlivě a bezpečně. Modely chybují a na datech odlišných od těch, na kterých byly testovány, se mohou chovat jinak. Testujte model v prostředí, ve kterém se bude používat. Zamyslete se nad tím, jak by mohl selhat, a zaveďte ochranná opatření odpovídající možným škodám. Skóre modelu nemusí vždy odpovídat skutečné pravděpodobnosti: model, který tvrdí, že si je „na 90 % jistý“, může mít pravdu méně než v 90 % případů.
* **Ochrana soukromí a zabezpečení**: Systémy AI by měly být zabezpečené a respektovat soukromí. Model si může zapamatovat části trénovacích dat a později je prozradit. Shromažďujte pouze citlivá data, která potřebujete, kontrolujte, kdo k nim má přístup, a posuzujte rizika během celého životního cyklu systému. Natrénování modelu na datech neznamená, že jsou tato data soukromá.
* **Inkluzivita**: Systémy AI by měly podporovat všechny lidi a zapojovat je bez ohledu na jejich zázemí. Při navrhování a testování systému zapojujte lidi s různými potřebami a zázemím, včetně lidí se zdravotním postižením. Ověřte, že je systém přístupný a dobře funguje i pro skupiny, které se v datech objevují zřídka.
* **Transparentnost**: Systémy AI by měly být srozumitelné. Informujte lidi o tom, kdy se AI používá, k čemu slouží a jaká jsou její omezení. Interpretovatelný model je takový, jehož rozhodnutí dokážou lidé vysvětlit. To je užitečné, ale samo o sobě to nedokazuje, že je systém bezpečný nebo spravedlivý.
* **Odpovědnost**: Za systémy AI by měli nést odpovědnost lidé. Určete, kteří lidé a organizace odpovídají za rozhodnutí, monitorování a řešení problémů. Lidský dohled funguje jen tehdy, když mají tito lidé pravomoc výsledek zpochybnit nebo opravit. Pouhé zapojení člověka do pracovního postupu nestačí.

## Nástroje pro zodpovědnou AI

Microsoft vyvinul [sadu nástrojů Responsible AI Toolbox](https://github.com/microsoft/responsible-ai-toolbox) , která obsahuje tyto nástroje:

* Panel interpretovatelnosti (InterpretML)
* Panel spravedlnosti (FairLearn)
* Panel analýzy chyb
* Panel zodpovědné AI, který zahrnuje

   - EconML – nástroj pro kauzální analýzu, zaměřený na otázky typu „co kdyby“
   - DiCE – nástroj pro kontrafaktuální analýzu, který vám umožní zjistit, které vlastnosti je třeba změnit, aby se změnilo rozhodnutí modelu

Další informace o etice AI najdete v [této lekci](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) v učebních osnovách strojového učení, která obsahuje úkoly.

## Opakování a samostudium

Absolvujte tento [vzdělávací modul](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) a dozvíte se více o zodpovědné AI.

## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->