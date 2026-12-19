# Multimodální sítě

Po úspěchu modelů transformerů při řešení úloh NLP byly podobné architektury použity také v počítačovém vidění. Multimodální modely kombinují různé druhy dat, například obrázky a text. V této lekci představíme CLIP, který přiřazuje text k obrázkům, a poté generátory, které vytvářejí obrázky z textu: DALL·E (vyřazený model, zde ponechaný jako historická ukázka) a hostované modely převodu textu na obrázek, které jej nahradily.

## Kontrastivní předtrénování jazyka a obrazu (CLIP)

Hlavní myšlenkou CLIP je porovnat textové zadání s obrázkem a určit, nakolik obrázek zadání odpovídá.

![CLIP používá samostatné kodéry obrázků a textu k porovnávání spárovaných reprezentací](../../../../../translated_images/cs/clip-arch.b3dbf20b4e8ed8be.webp)

> *Obrázek z [blogového příspěvku OpenAI o CLIP](https://openai.com/index/clip/)*

Model se trénuje na obrázcích získaných z internetu a jejich popiscích. Pro každou dávku vezmeme N dvojic (obrázek, text), a převedeme je na vektorové reprezentace I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Tyto reprezentace se pak vzájemně porovnají. Ztrátová funkce je definována tak, aby maximalizovala kosinovou podobnost mezi vektory odpovídajícími jedné dvojici (např. I<sub>i</sub> a T<sub>i</sub>), a minimalizovala kosinovou podobnost mezi všemi ostatními dvojicemi. Proto se tento přístup nazývá **kontrastivní**.

Model CLIP a knihovna jsou dostupné v [repozitáři OpenAI na GitHubu](https://github.com/openai/CLIP). Tento přístup je popsán v [blogovém příspěvku OpenAI o CLIP](https://openai.com/index/clip/)a podrobněji v článku [Učení přenositelných vizuálních modelů z dohledu přirozeného jazyka](https://arxiv.org/pdf/2103.00020.pdf).

Po předtrénování tohoto modelu mu můžeme předložit obrázky a textová zadání a získat skóre podobnosti. Použitím softmaxu na skóre získáme relativní hodnoty pro zadané kandidáty, nikoli kalibrované pravděpodobnosti, že je popis pravdivý. Skóre a predikce závisí na zvolených zadáních a alternativách. CLIP lze použít pro několik úloh:

**Klasifikace obrázků**

Předpokládejme, že potřebujeme klasifikovat obrázky například na kočky, psy a lidi. V takovém případě můžeme modelu předat obrázek a několik textových zadání: "*obrázek kočky*", "*obrázek psa*", "*obrázek člověka*". Vyberte zadání s nejvyšším skóre podobnosti, ale mějte na paměti, že správný popis nemusí být mezi nabízenými možnostmi.

![Stejné schéma CLIP: každý obrázek se porovnává se všemi textovými zadáními v mřížce; klasifikace vybere nejvyšší skóre v řádku daného obrázku](../../../../../translated_images/cs/clip-class.3af42ef0b2b19369.webp)

> *Obrázek z [blogového příspěvku OpenAI o CLIP](https://openai.com/index/clip/)*

**Vyhledávání obrázků podle textu**

Můžeme postupovat i opačně. Pokud máme sbírku obrázků, předáme ji modelu spolu s textovým zadáním – výsledkem bude obrázek, který se danému zadání nejvíce podobá.

## ✍️ Příklad: [Použití CLIP ke klasifikaci obrázků a vyhledávání obrázků](Clip.ipynb)

Otevřete [Clip.ipynb](Clip.ipynb) sešit a podívejte se na CLIP v praxi.

## Generování obrázků pomocí VQGAN+CLIP

CLIP lze použít také ke **generování obrázků** z textového zadání. K tomu potřebujeme **generativní model** schopný generovat obrázky na základě vektorového vstupu. Jeden z takových modelů se nazývá [VQGAN](https://compvis.github.io/taming-transformers/) (GAN s vektorovou kvantizací).

Přístup VQGAN kombinuje konvoluční kodér a dekodér obrázků s naučenou **kódovou knihou**, – souborem opakovaně použitelných částí obrázků. Během trénování pomáhá dekodéru vytvářet realistické detaily diskriminátor založený na výřezech **diskriminátor** pomáhá dekodéru vytvářet realistické detaily. Jde o síť, která posuzuje, zda každý výřez obrázku vypadá skutečně. Autoregresní transformer se pak učí předpovídat posloupnosti položek kódové knihy, což umožňuje původnímu modelu generovat nové obrázky. Samostatná optimalizace řízená CLIP může použít dekodér, aniž by vzorkovala výstupy z tohoto transformeru.

Více informací o VQGAN najdete na webu [Taming Transformers](https://compvis.github.io/taming-transformers/) .

VQGAN ani běžný GAN nezaručují, že každý vstup povede ke smysluplnému obrázku. Řízení pomocí CLIP umožňuje nasměrovat generování k textovému popisu, ale nezaručuje, že mu výsledek bude odpovídat.

![Generátor vytvoří obrázek, který CLIP porovná s textovým zadáním; toto porovnání řídí optimalizaci](../../../../../translated_images/cs/vqgan.5027fe05051dfa31.webp)

Abychom vygenerovali obrázek odpovídající textovému zadání, začneme náhodným vektorem kódování, který předáme modelu VQGAN a získáme obrázek. CLIP pak vypočítá ztrátovou funkci vyjadřující, nakolik obrázek odpovídá textovému zadání. Cílem je tuto ztrátu minimalizovat a pomocí zpětného šíření upravovat parametry vstupního vektoru.

Knihovna, která implementovala VQGAN+CLIP, se jmenovala [Pixray](https://github.com/pixray/pixray). Její hlavní větev se od roku 2022 nezměnila, proto ji berte jako historickou ukázku, nikoli jako nástroj, se kterým byste měli začínat.

![Obrázek vytvořený pomocí Pixray](../../../../../translated_images/cs/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Obrázek vytvořený pomocí Pixray](../../../../../translated_images/cs/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Obrázek vytvořený pomocí Pixray](../../../../../translated_images/cs/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Obrázek vygenerovaný ze zadání *akvarelový portrét mladého učitele literatury s knihou, detailní záběr* | Obrázek vygenerovaný ze zadání *olejový portrét mladé učitelky informatiky s počítačem, detailní záběr* | Obrázek vygenerovaný ze zadání *olejový portrét staršího učitele matematiky před tabulí, detailní záběr*

> Obrázky ze sbírky **Umělí učitelé** od [Dmitrije Soshnikova](http://soshnikov.com)

## DALL·E (vyřazený) a co jej nahradilo

DALL·E byla první široce známá rodina modelů OpenAI pro převod textu na obrázek. Je **vyřazená**, a dnes ji tedy nelze spustit. Přesto stojí za to ji znát jako historický milník, protože obě verze využívaly odlišné principy.

* **DALL·E 1** ([oznámení](https://openai.com/index/dall-e/)) byla verze GPT-3 s 12 miliardami parametrů. Text a obrázek četla jako jediný proud tokenů, takže mohla pokračovat v textovém zadání pomocí tokenů obrázku.
* **DALL·E 2** ([oznámení](https://openai.com/index/dall-e-2/)) používala **difuzní model** řízený obrazovými embeddingy CLIP namísto jediného proudu tokenů. Difuzní model začíná náhodným šumem, který postupně odstraňuje. Viz [popis výzkumu autorů](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

Stránka OpenAI o [vyřazování modelů](https://developers.openai.com/api/docs/deprecations) (zobrazená 11. 12. 2026) uvádí `dall-e-2` a `dall-e-3` s datem ukončení provozu 12. května 2026 a jako náhradu odkazuje na průvodce generováním obrázků. Seznam na webu Microsoft Learn, [seznam modelů prodávaných přímo prostřednictvím Azure](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (zobrazený 11. 12. 2026) již žádný model DALL·E neuvádí. Nepodařilo se nám ověřit, kdy přestal být dostupný DALL·E 1.

### Současné modely převodu textu na obrázek

V Microsoft Foundry pocházejí současné modely převodu textu na obrázek především ze dvou rodin: modely OpenAI **gpt-image** a modely Microsoftu **MAI-Image** . Stránka Learn uvedená výše obsahuje modely gpt-image a volitelná laboratoř [s modely MAI pro obrázky](../../4-ComputerVision/X1-MAIVision/README.md) používá rozhraní API MAI-Image.

Jak se liší od přístupů z let 2021 a 2022? Difuze, princip stojící za DALL·E 2, je dnes běžným základem generátorů obrázků a Microsoft v [kartě modelu](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (PDF, který jsme četli, je datován listopadem 2026)popisuje MAI-Image 2.7 jako difuzní model. Srovnatelný popis architektury modelů gpt-image jsme nenašli, proto o jejich architektuře nic netvrdíme. Dva praktické rozdíly lze ověřit snadněji: současné modely umí také **upravovat** obrázek, který jim poskytnete, a používáte je jako hostovanou službu s vlastním nasazením, nikoli tak, že byste sami spouštěli model.

Názvy modelů i data se rychle mění, takže tato tabulka zachycuje pouze aktuální stav a není doporučením. Před použitím modelu si ověřte [harmonogram vyřazování modelů ve Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) .

**Modely pro práci s obrázky k prosinci 2026** (Microsoft Learn, zobrazeno 11. 12. 2026)

| Model | Fáze | Datum vyřazení |
|---|---|---|
| gpt-image-1 | Preview | 2026-10-28 (již vyřazen) |
| gpt-image-1-mini | GA | 2027-04-07 |
| gpt-image-1.5 | GA | 2027-06-16 |
| gpt-image-2 | GA | 2027-10-21 |
| gpt-image-2.5-flare | GA | 2027-09-09 |
| gpt-image-2.5-sunburst | GA | 2027-09-09 |
| MAI-Image-2.6 a 2.6-Flash | GA podle harmonogramu vyřazování, Preview na stránce modelů | 2027-05-01 |
| MAI-Image-2.7 a 2.7-Flash | Preview | není uvedeno |

Data pro vlastní rozhraní API OpenAI se mohou lišit od dat Azure. Například stránka OpenAI o vyřazování modelů uvádí `gpt-image-2` s datem ukončení provozu 10. února 2027, tedy dříve než je výše uvedené datum Azure. Vždy si ověřte platformu, kterou budete používat. Nepodařilo se nám ani potvrdit, zda je každý model dostupný novým uživatelům, nebo zda je nutná registrace; stránka Microsoftu [o omezeném přístupu](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) uvádí, že registrace je nutná pouze u modelů označených jako dostupné s omezeným přístupem.

### Převod textu na video

Modely umí také generovat krátká videa z textu. Nejznámější je Sora od OpenAI. Článek nápovědy OpenAI [v centru nápovědy](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (zobrazený 11. 12. 2026) uvádí, že webová a aplikační verze Sory byly ukončeny 26. dubna 2026 a rozhraní API Sora 24. září 2026. Stejná stránka o vyřazování modelů uvádí `sora-2` bez přímé náhrady. Přesto stránka modelů Microsoft Learn téhož dne stále popisovala `sora-2` jako „ve verzi Preview“ a datum ukončení provozu v Azure jsme nemohli ověřit. Zdroje si tedy odporují, a proto tato lekce žádný model pro tvorbu videa nepoužívá ani nedoporučuje.

## Obrázky z roku 2023

Tyto tři obrázky byly vytvořeny v červnu 2023 pomocí DALL·E 2, který je nyní vyřazený. Ukazují, co tehdejší generátory obrázků dokázaly; pokud chcete experiment zopakovat, použijte současný model.

![Detailní akvarelový portrét mladého učitele literatury s knihou](../../../../../translated_images/cs/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Detailní olejový portrét mladé učitelky informatiky s počítačem](../../../../../translated_images/cs/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Olejový portrét staršího učitele matematiky stojícího před tabulí](../../../../../translated_images/cs/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Červen 2023, DALL·E 2 (vyřazený). Zadání: *akvarelový portrét mladého učitele literatury s knihou, detailní záběr* | Červen 2023, DALL·E 2 (vyřazený). Zadání: *olejový portrét mladé učitelky informatiky s počítačem, detailní záběr* | Červen 2023, DALL·E 2 (vyřazený). Zadání: *olejový portrét staršího učitele matematiky před tabulí, detailní záběr*

Vygenerované obrázky mohou odrážet předsudky v trénovacích datech nebo zkreslovat lidi a detaily. Posuďte, zda výstupy odpovídají zamýšlenému použití, informujte lidi, že obrázek vytvořila umělá inteligence, a nepovažujte vygenerovaný obsah za důkaz.

## Vyzkoušení hostovaného modelu převodu textu na obrázek

Pokud chcete generovat a upravovat obrázky pomocí současného hostovaného modelu, podívejte se na volitelnou laboratoř [s modely MAI pro obrázky](../../4-ComputerVision/X1-MAIVision/README.md). Potřebujete účet Azure, každá vytvořená fotka je zpoplatněna a živě byla otestována na jednom modelu 11. 12. 2026.

## Odkazy

* Článek o VQGAN: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* Článek o CLIP: [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->