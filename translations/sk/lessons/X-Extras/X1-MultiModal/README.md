# Multimodálne siete

Po úspechu transformačných modelov pri riešení úloh NLP sa podobné architektúry začali používať aj v počítačovom videní. Multimodálne modely kombinujú rôzne druhy údajov, napríklad obrázky a text. V tejto lekcii predstavíme model CLIP, ktorý porovnáva obrázky s textom, a potom generátory, ktoré vytvárajú obrázky z textu: DALL·E (vyradený model, zachovaný ako historická ukážka) a hostované modely na prevod textu na obrázok, ktoré ho nahradili.

## Kontrastívne predtrénovanie jazyka a obrázkov (CLIP)

Hlavnou myšlienkou modelu CLIP je porovnávať textové zadania s obrázkom a určiť, ako dobre obrázok zodpovedá zadaniu.

![CLIP používa samostatné obrazové a textové enkodéry na porovnávanie reprezentácií dvojíc](../../../../../translated_images/sk/clip-arch.b3dbf20b4e8ed8be.webp)

> *Obrázok z [blogového príspevku OpenAI o modeli CLIP](https://openai.com/index/clip/)*

Model sa trénuje na obrázkoch získaných z internetu a ich popisoch. Pre každú dávku vezmeme N dvojíc (obrázok, text), a prevedieme ich na vektorové reprezentácie I<sub>1</sub>, ..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Tieto reprezentácie sa potom navzájom porovnajú. Strata je definovaná tak, aby maximalizovala kosínusovú podobnosť medzi vektormi zodpovedajúcimi jednej dvojici (napr. I<sub>i</sub> a T<sub>i</sub>), a minimalizovala kosínusovú podobnosť medzi všetkými ostatnými dvojicami. Preto sa tento prístup nazýva **kontrastívny**.

Model a knižnica CLIP sú dostupné v [úložisku GitHub spoločnosti OpenAI](https://github.com/openai/CLIP). Tento prístup je opísaný v [blogovom príspevku OpenAI o modeli CLIP](https://openai.com/index/clip/)a podrobnejšie v článku [Učenie prenositeľných vizuálnych modelov z prirodzeného jazykového dohľadu](https://arxiv.org/pdf/2103.00020.pdf).

Po predtrénovaní tohto modelu mu môžeme poskytnúť obrázky a textové zadania a získať skóre podobnosti. Použitím funkcie softmax na tieto skóre získame relatívne hodnoty pre zadané možnosti, nie kalibrované pravdepodobnosti toho, že je opis pravdivý. Skóre a predpovede závisia od zvolených zadaní a alternatív. CLIP možno použiť na viaceré úlohy:

**Klasifikácia obrázkov**

Predstavme si, že potrebujeme klasifikovať obrázky, napríklad na mačky, psy a ľudí. V takom prípade môžeme modelu poskytnúť obrázok a sériu textových zadaní: "*obrázok mačky*", "*obrázok psa*", "*obrázok človeka*". Vyberte zadanie s najvyšším skóre podobnosti a nezabudnite, že správny opis nemusí byť medzi možnosťami.

![Rovnaký diagram modelu CLIP: každý obrázok sa porovnáva so všetkými textovými zadaniami v mriežke; pri klasifikácii sa v riadku daného obrázka vyberie najvyššie skóre](../../../../../translated_images/sk/clip-class.3af42ef0b2b19369.webp)

> *Obrázok z [blogového príspevku OpenAI o modeli CLIP](https://openai.com/index/clip/)*

**Vyhľadávanie obrázkov pomocou textu**

Môžeme postupovať aj opačne. Ak máme kolekciu obrázkov, môžeme modelu poskytnúť túto kolekciu a textové zadanie – výsledkom bude obrázok, ktorý sa najviac podobá danému zadaniu.

## ✍️ Príklad: [Použitie modelu CLIP na klasifikáciu a vyhľadávanie obrázkov](Clip.ipynb)

Otvorte [Clip.ipynb](Clip.ipynb) poznámkový blok a pozrite sa na CLIP v praxi.

## Generovanie obrázkov pomocou VQGAN+CLIP

CLIP možno použiť aj na **generovanie obrázkov** z textového zadania. Na to potrebujeme **generačný model** schopný generovať obrázky na základe vektora ako vstupu. Jedným z takýchto modelov je [VQGAN](https://compvis.github.io/taming-transformers/) (generatívna adversariálna sieť s vektorovou kvantizáciou).

Prístup VQGAN kombinuje konvolučný enkodér a dekodér obrázkov s naučenou **kódovou knihou**, kolekciou opakovane použiteľných častí obrázkov. Počas trénovania pomáha dekodéru vytvárať realistické detaily diskriminátor založený na obrazových výrezoch **diskriminátor** je sieť, ktorá posudzuje, či každý výrez obrázka vyzerá realisticky. Autoregresný transformátor sa potom učí predpovedať sekvencie položiek kódovej knihy, čím sa v pôvodnej práci generujú nové obrázky. Samostatná optimalizácia riadená modelom CLIP môže používať dekodér bez vzorkovania z tohto transformátora.

Viac informácií o VQGAN nájdete na [webovej stránke Taming Transformers](https://compvis.github.io/taming-transformers/) .

Ani VQGAN, ani bežná GAN nezaručujú, že každý vstup vytvorí súvislý obrázok. Riadenie pomocou CLIP umožňuje nasmerovať generovanie podľa textového opisu, no nezaručuje, že mu výsledok bude zodpovedať.

![Generátor vytvorí obrázok, ktorý CLIP porovná s textovým zadaním; toto porovnanie usmerňuje optimalizáciu](../../../../../translated_images/sk/vqgan.5027fe05051dfa31.webp)

Ak chceme vygenerovať obrázok zodpovedajúci textovému zadaniu, začneme náhodným kódovacím vektorom, ktorý sa prevedie cez VQGAN a vytvorí obrázok. Potom sa pomocou CLIP vypočíta strata, ktorá vyjadruje, ako dobre obrázok zodpovedá textovému zadaniu. Cieľom je túto stratu minimalizovať pomocou spätného šírenia, ktorým sa upravujú parametre vstupného vektora.

Knižnica, ktorá implementovala VQGAN+CLIP, sa volala [Pixray](https://github.com/pixray/pixray). Jej hlavná vetva sa od roku 2022 nezmenila, preto ju považujte za historický príklad, nie za nástroj, s ktorým treba začať.

![Obrázok vytvorený pomocou Pixray](../../../../../translated_images/sk/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Obrázok vytvorený pomocou Pixray](../../../../../translated_images/sk/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Obrázok vytvorený pomocou Pixray](../../../../../translated_images/sk/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Obrázok vygenerovaný zo zadania *akvarelový portrét zblízka mladého učiteľa literatúry s knihou* | Obrázok vygenerovaný zo zadania *olejový portrét zblízka mladej učiteľky informatiky s počítačom* | Obrázok vygenerovaný zo zadania *olejový portrét zblízka staršieho učiteľa matematiky pred tabuľou*

> Obrázky z kolekcie **Umelí učitelia** od autora [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (vyradený) a jeho náhrady

DALL·E bola prvá široko známa rodina modelov spoločnosti OpenAI na prevod textu na obrázok. Je **vyradená**, preto ju dnes nemožno spustiť. Stále však stojí za to poznať ju z historického hľadiska, pretože jej dve verzie využívali odlišné prístupy.

* **DALL·E 1** ([oznámenie](https://openai.com/index/dall-e/)) bola verzia modelu GPT-3 s 12 miliardami parametrov. Text a obrázok spracúvala ako jeden prúd tokenov, takže mohla pokračovať v textovom zadaní pomocou tokenov obrázka.
* **DALL·E 2** ([oznámenie](https://openai.com/index/dall-e-2/)) používala **difúzny model** riadený obrazovými embeddingmi CLIP namiesto jedného prúdu tokenov. Difúzny model začína náhodným šumom, ktorý postupne odstraňuje. Pozrite si [opis výskumu od autorov](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

Stránka spoločnosti OpenAI o [vyradení modelov](https://developers.openai.com/api/docs/deprecations) (zobrazená 2026-12-11) uvádza `dall-e-2` a `dall-e-3` s dátumom vypnutia 12. mája 2026 a odkazuje na príručku generovania obrázkov ako náhradu. Zoznam modelov predávaných priamo cez Azure v Microsoft Learn [zoznam modelov predávaných priamo cez Azure](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (zobrazený 2026-12-11) už neobsahuje žiadny model DALL·E. Nepodarilo sa nám potvrdiť, kedy prestal byť dostupný model DALL·E 1.

### Súčasné modely na prevod textu na obrázok

V Microsoft Foundry pochádzajú súčasné modely na prevod textu na obrázok najmä z dvoch rodín: modelov spoločnosti OpenAI **gpt-image** a modelov spoločnosti Microsoft **MAI-Image** . Stránka Learn uvedená vyššie uvádza modely gpt-image a voliteľné cvičenie s [obrazovými modelmi MAI](../../4-ComputerVision/X1-MAIVision/README.md) používa API MAI-Image.

Čím sa líšia od prístupov z rokov 2021 a 2022? Difúzia, ktorá bola základom modelu DALL·E 2, je dnes bežným základom generátorov obrázkov a Microsoft vo svojej [karte modelu](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (PDF, ktorý sme si prečítali, je datovaný novembrom 2026)opisuje MAI-Image 2.7 ako model založený na difúzii. Porovnateľný opis architektúry modelov gpt-image sa nám nepodarilo nájsť, preto o nej nič netvrdíme. Ľahšie sa dajú overiť dva praktické rozdiely: súčasné modely dokážu obrázok, ktorý im poskytnete, aj **upravovať** a používate ich ako hostovanú službu s vlastným nasadením, nie tak, že model spúšťate sami.

Názvy a dátumy modelov sa rýchlo menia, preto je táto tabuľka len momentkou, nie odporúčaním. Pred použitím ľubovoľného modelu si pozrite [harmonogram vyradenia modelov Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) .

**Obrazové modely k decembru 2026** (Microsoft Learn, zobrazené 2026-12-11)

| Model | Fáza | Dátum vyradenia |
|---|---|---|
| gpt-image-1 | Ukážková verzia | 2026-10-28 (už vyradený) |
| gpt-image-1-mini | Všeobecne dostupný | 2027-04-07 |
| gpt-image-1.5 | Všeobecne dostupný | 2027-06-16 |
| gpt-image-2 | Všeobecne dostupný | 2027-10-21 |
| gpt-image-2.5-flare | Všeobecne dostupný | 2027-09-09 |
| gpt-image-2.5-sunburst | Všeobecne dostupný | 2027-09-09 |
| MAI-Image-2.6 a 2.6-Flash | Všeobecne dostupné podľa harmonogramu vyradenia, ukážková verzia na stránke modelov | 2027-05-01 |
| MAI-Image-2.7 a 2.7-Flash | Ukážková verzia | neuvedené |

Dátumy pre vlastné API spoločnosti OpenAI sa môžu líšiť od dátumov pre Azure. Napríklad stránka spoločnosti OpenAI o vyradení modelov uvádza `gpt-image-2` s dátumom vypnutia 10. februára 2027, teda skôr ako dátum Azure uvedený vyššie. Vždy si overte platformu, ktorú budete používať. Nepodarilo sa nám ani potvrdiť, či je každý model dostupný novým používateľom alebo vyžaduje registráciu; stránka spoločnosti Microsoft o [obmedzenom prístupe](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) uvádza, že registrácia je potrebná iba pri modeloch označených ako modely s obmedzeným prístupom.

### Prevod textu na video

Modely dokážu z textu generovať aj krátke videá. Najznámejším je Sora od spoločnosti OpenAI. Článok pomoci spoločnosti OpenAI [v článku pomoci](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (zobrazenom 2026-12-11) uvádza, že webová a aplikačná verzia Sora bola ukončená 26. apríla 2026 a API Sora 24. septembra 2026. Na tej istej stránke o vyradení modelov sa uvádza `sora-2` bez priamej náhrady. Microsoft Learn však v ten istý deň na stránke modelov stále opisoval `sora-2` ako model „vo verzii Preview“ a nepodarilo sa nám overiť dátum jeho vypnutia v Azure. Keďže zdroje si odporujú, táto lekcia nepoužíva ani neodporúča žiadny model na generovanie videa.

## Obrázky z roku 2023

Tieto tri obrázky boli vytvorené v júni 2023 pomocou modelu DALL·E 2, ktorý je dnes vyradený. Ukazujú, čo vtedy dokázali generátory obrázkov; ak chcete experiment zopakovať, použite súčasný model.

![Akvarelový portrét zblízka mladého učiteľa literatúry s knihou](../../../../../translated_images/sk/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Olejový portrét zblízka mladej učiteľky informatiky s počítačom](../../../../../translated_images/sk/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Olejový portrét staršieho učiteľa matematiky stojaceho pred tabuľou](../../../../../translated_images/sk/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Jún 2023, DALL·E 2 (vyradený). Zadanie: *akvarelový portrét zblízka mladého učiteľa literatúry s knihou* | Jún 2023, DALL·E 2 (vyradený). Zadanie: *olejový portrét zblízka mladej učiteľky informatiky s počítačom* | Jún 2023, DALL·E 2 (vyradený). Zadanie: *olejový portrét zblízka staršieho učiteľa matematiky pred tabuľou*

Vygenerované obrázky môžu odrážať skreslenia v trénovacích údajoch alebo nesprávne zobrazovať ľudí a detaily. Výstupy posudzujte podľa zamýšľaného použitia, informujte ľudí, keď je obrázok vytvorený umelou inteligenciou, a nepovažujte vygenerovaný obsah za dôkaz.

## Vyskúšanie hostovaného modelu na prevod textu na obrázok

Ak chcete generovať a upravovať obrázky pomocou súčasného hostovaného modelu, pozrite si voliteľné cvičenie s [obrazovými modelmi MAI](../../4-ComputerVision/X1-MAIVision/README.md). Vyžaduje účet Azure, za každý obrázok sa platí a 2026-12-11 bolo naživo otestované na jednom modeli.

## Referencie

* Článok o VQGAN: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* Článok o CLIP: [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->