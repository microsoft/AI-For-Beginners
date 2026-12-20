# Večmodalna omrežja

Po uspehu transformatorskih modelov pri reševanju nalog NLP so podobne arhitekture uporabili tudi v računalniškem vidu. Večmodalni modeli združujejo različne vrste podatkov, kot so slike in besedilo. V tej lekciji bomo predstavili CLIP, ki povezuje slike z besedilom, nato pa generatorje, ki ustvarjajo slike iz besedila: DALL·E (umikani model, ohranjen kot zgodovinski primer) ter gostujoče modele za pretvorbo besedila v slike, ki so ga nadomestili.

## Kontrastivno predhodno učenje jezika in slik (CLIP)

Glavna zamisel CLIP-a je, da lahko besedilne pozive primerjamo s sliko in ugotovimo, kako dobro slika ustreza pozivu.

![CLIP uporablja ločena kodirnika za slike in besedilo, da primerja predstavitve parov](../../../../../translated_images/sl/clip-arch.b3dbf20b4e8ed8be.webp)

> *Slika iz [objave OpenAI o CLIP-u](https://openai.com/index/clip/)*

Model se uči na slikah, pridobljenih z interneta, in njihovih napisih. Za vsako serijo vzamemo N parov (slike in besedila), ter jih pretvorimo v vektorske predstavitve I<sub>1</sub>, ..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Te predstavitve nato povežemo. Funkcija izgube je določena tako, da maksimizira kosinusno podobnost med vektorjema, ki ustrezata enemu paru (npr. I<sub>i</sub> in T<sub>i</sub>), in minimizira kosinusno podobnost med vsemi drugimi pari. Zato se ta pristop imenuje **kontrastivni**.

Model CLIP in knjižnica sta na voljo v [skladišču OpenAI na GitHubu](https://github.com/openai/CLIP). Pristop je opisan v [objavi OpenAI o CLIP-u](https://openai.com/index/clip/), podrobneje pa v članku [Učenje prenosljivih vizualnih modelov z nadzorom iz naravnega jezika](https://arxiv.org/pdf/2103.00020.pdf).

Ko je model vnaprej naučen, mu lahko podamo slike in besedilne pozive ter pridobimo ocene podobnosti. Uporaba funkcije softmax na ocenah da relativne vrednosti za podane možnosti, ne pa kalibriranih verjetnosti, da je opis resničen. Ocene in napovedi so odvisne od izbranih pozivov in alternativ. CLIP lahko uporabimo za več nalog:

**Klasifikacija slik**

Recimo, da moramo slike razvrstiti med mačke, pse in ljudi. V tem primeru lahko modelu podamo sliko in več besedilnih pozivov: "*slika mačke*", "*slika psa*", "*slika človeka*". Izberemo poziv z najvišjo oceno podobnosti, pri tem pa upoštevamo, da med možnostmi morda ni pravilnega opisa.

![Isti diagram CLIP-a: vsaka slika se primerja z vsakim besedilnim pozivom v mreži; pri klasifikaciji izberemo najvišjo oceno v vrstici posamezne slike](../../../../../translated_images/sl/clip-class.3af42ef0b2b19369.webp)

> *Slika iz [objave OpenAI o CLIP-u](https://openai.com/index/clip/)*

**Iskanje slik na podlagi besedila**

Lahko naredimo tudi nasprotno. Če imamo zbirko slik, lahko modelu podamo to zbirko in besedilni poziv – model nam vrne sliko, ki je najbolj podobna danemu pozivu.

## ✍️ Primer: [Uporaba CLIP-a za klasifikacijo in iskanje slik](Clip.ipynb)

Odprite zvezek [Clip.ipynb](Clip.ipynb) in si oglejte CLIP v praksi.

## Ustvarjanje slik z VQGAN+CLIP

CLIP lahko uporabimo tudi za **ustvarjanje slik** iz besedilnega poziva. Za to potrebujemo **generatorski model** ki bo lahko ustvarjal slike na podlagi vektorskega vhoda. Eden takih modelov se imenuje [VQGAN](https://compvis.github.io/taming-transformers/) (generativno nasprotniška mreža z vektorsko kvantizacijo).

Pristop VQGAN združuje konvolucijski kodirnik in dekodirnik slik z naučeno **kodno knjigo**, – zbirko ponovno uporabljivih delov slik. Med učenjem dekodirniku pri ustvarjanju realističnih podrobnosti pomaga na zaplatah temelječ **diskriminator** . To je omrežje, ki presoja, ali je vsaka zaplata slike videti resnična. Avtoregresijski transformator se nato nauči napovedovati zaporedja vnosov kodne knjige; tako izvirno delo ustvarja nove slike. Ločena optimizacija, vodena s CLIP-om, lahko uporablja dekodirnik brez vzorčenja iz tega transformatorja.

Več o VQGAN-u preberite na spletnem mestu [Taming Transformers](https://compvis.github.io/taming-transformers/) .

Niti VQGAN niti običajni GAN ne zagotavljata skladne slike za vsak vhod. Vodenje s CLIP-om omogoča usmerjanje ustvarjanja v smer besedilnega opisa, ne zagotavlja pa, da se bo rezultat z njim ujemal.

![Generator ustvari sliko, ki jo CLIP primerja z besedilnim pozivom; primerjava usmerja optimizacijo](../../../../../translated_images/sl/vqgan.5027fe05051dfa31.webp)

Za ustvarjanje slike, ki ustreza besedilnemu pozivu, začnemo z naključnim vektorjem kodiranja, ki ga podamo modelu VQGAN, da ustvari sliko. Nato uporabimo CLIP za izračun funkcije izgube, ki pokaže, kako dobro slika ustreza besedilnemu pozivu. Cilj je minimizirati to izgubo; parametre vhodnega vektorja prilagajamo z vzvratnim širjenjem.

Knjižnica, ki je implementirala VQGAN+CLIP, je bila [Pixray](https://github.com/pixray/pixray). Njena glavna veja se od leta 2022 ni spremenila, zato jo obravnavajte kot zgodovinski primer, ne kot orodje, s katerim bi začeli.

![Slika, ustvarjena s Pixrayem](../../../../../translated_images/sl/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Slika, ustvarjena s Pixrayem](../../../../../translated_images/sl/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Slika, ustvarjena s Pixrayem](../../../../../translated_images/sl/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Slika, ustvarjena na podlagi poziva *akvarelni portret mladega učitelja književnosti, od blizu, s knjigo* | Slika, ustvarjena na podlagi poziva *oljni portret mlade učiteljice računalništva, od blizu, z računalnikom* | Slika, ustvarjena na podlagi poziva *oljni portret starejšega učitelja matematike pred tablo, od blizu*

> Slike iz zbirke **Umetni učitelji** avtorja [Dmitrija Soshnikova](http://soshnikov.com)

## DALL·E (umik in) kaj ga je nadomestilo

DALL·E je bila prva splošno znana družina modelov OpenAI za pretvorbo besedila v slike. Zdaj je **umiknjena**, zato je danes ne morete več uporabljati. Kljub temu jo je vredno poznati kot del zgodovine, saj sta različici uporabljali dve različni zamisli.

* **DALL·E 1** ([napoved](https://openai.com/index/dall-e/)) je bila različica GPT-3 z 12 milijardami parametrov. Besedilo in sliko je obravnavala kot en sam tok žetonov, zato je lahko nadaljevala besedilni poziv z žetoni slike.
* **DALL·E 2** ([napoved](https://openai.com/index/dall-e-2/)) je uporabljala **difuzijski model** ki so ga vodile slikovne vdelave CLIP-a namesto enega toka žetonov. Difuzijski model začne z naključnim šumom in ga postopoma odstranjuje. Oglejte si [opis raziskave avtorjev](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

Na strani OpenAI za [umik modelov](https://developers.openai.com/api/docs/deprecations) ((stanje na dan 2026-12-11)) sta navedena `dall-e-2` in `dall-e-3` z datumom ukinitve 12. maja 2026; kot nadomestilo je naveden njihov vodnik za ustvarjanje slik. Na seznamu storitve Microsoft Learn z [modeli, ki jih Azure prodaja neposredno](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) ((stanje na dan 2026-12-11)) ni več nobenega modela DALL·E. Nismo mogli potrditi, kdaj DALL·E 1 ni bil več na voljo.

### Današnji modeli za pretvorbo besedila v slike

V Microsoft Foundry večino današnjih modelov za pretvorbo besedila v slike najdemo v dveh družinah: OpenAI-jevi modeli **gpt-image** in Microsoftovi modeli **MAI-Image** . Na zgoraj navedeni strani Learn so našteti modeli gpt-image, izbirni laboratorij [Modeli MAI za ustvarjanje slik](../../4-ComputerVision/X1-MAIVision/README.md) pa uporablja API MAI-Image.

V čem se razlikujejo od pristopov iz let 2021 in 2022? Difuzija, zamisel v ozadju DALL·E 2, je danes običajna osnova za generatorje slik, Microsoft pa v svojem [opisu modela](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (PDF, ki smo ga prebrali, je datiran z novembrom 2026)opisuje MAI-Image 2.7 kot model, ki temelji na difuziji. Primerljivega opisa arhitekture za modele gpt-image nismo našli, zato ga ne pripisujemo. Lažje je preveriti dve praktični razliki: današnji modeli lahko tudi **urejajo** sliko, ki jo podate, uporabljate pa jih kot gostujočo storitev z lastno uvedbo, namesto da bi model zagnali sami.

Imena modelov in datumi se hitro spreminjajo, zato je ta tabela zgolj trenutni pregled, ne priporočilo. Pred uporabo katerega koli modela preverite [urnik umika modelov Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) .

**Slikovni modeli na dan decembra 2026** (Microsoft Learn, stanje na dan 2026-12-11)

| Model | Faza | Datum umika |
|---|---|---|
| gpt-image-1 | Predogled | 2026-10-28 (že umaknjen) |
| gpt-image-1-mini | Splošna razpoložljivost | 2027-04-07 |
| gpt-image-1.5 | Splošna razpoložljivost | 2027-06-16 |
| gpt-image-2 | Splošna razpoložljivost | 2027-10-21 |
| gpt-image-2.5-flare | Splošna razpoložljivost | 2027-09-09 |
| gpt-image-2.5-sunburst | Splošna razpoložljivost | 2027-09-09 |
| MAI-Image-2.6 in 2.6-Flash | Splošna razpoložljivost na urniku umika, predogled na strani z modeli | 2027-05-01 |
| MAI-Image-2.7 in 2.7-Flash | Predogled | ni navedeno |

Datumi za lastni API OpenAI se lahko razlikujejo od datumov za Azure. Na primer, na strani OpenAI za umike je naveden model `gpt-image-2` z datumom ukinitve 10. februarja 2027, kar je prej kot zgoraj navedeni datum za Azure. Vedno preverite platformo, ki jo boste uporabljali. Prav tako nismo mogli potrditi, ali so vsi modeli na voljo novim uporabnikom ali je potrebna registracija; Microsoftova stran [z omejenim dostopom](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) navaja, da je registracija potrebna samo za modele, označene kot modeli z omejenim dostopom.

### Pretvorba besedila v video

Modeli lahko iz besedila ustvarijo tudi kratke videoposnetke. Najbolj znan je Sora podjetja OpenAI. V članku za pomoč OpenAI [članek za pomoč](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) ((stanje na dan 2026-12-11)) navaja, da sta bili spletna in aplikacijska različica Sore ukinjeni 26. aprila 2026, API Sora pa 24. septembra 2026. Na isti strani z umiki je naveden model `sora-2` brez neposredne zamenjave. Kljub temu je bila na strani z modeli Microsoft Learn istega dne še vedno opisana kot model `sora-2` »v predogledu«, datuma ukinitve v Azure pa nismo mogli preveriti. Ker se viri ne ujemajo, ta lekcija ne uporablja videomodela in ga ne priporoča.

## Slike iz leta 2023

Te tri slike so bile ustvarjene junija 2023 z modelom DALL·E 2, ki je zdaj umaknjen. Prikazujejo, kaj so generatorji slik takrat zmogli; če želite ponoviti poskus, uporabite aktualni model.

![Akwarelni portret mladega učitelja književnosti s knjigo, od blizu](../../../../../translated_images/sl/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Oljni portret mlade učiteljice računalništva z računalnikom, od blizu](../../../../../translated_images/sl/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Oljni portret starejšega učitelja matematike pred tablo](../../../../../translated_images/sl/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Junij 2023, DALL·E 2 (umiknjen). Poziv: *akvarelni portret mladega učitelja književnosti, od blizu, s knjigo* | Junij 2023, DALL·E 2 (umiknjen). Poziv: *oljni portret mlade učiteljice računalništva, od blizu, z računalnikom* | Junij 2023, DALL·E 2 (umiknjen). Poziv: *oljni portret starejšega učitelja matematike pred tablo, od blizu*

Ustvarjene slike lahko odražajo pristranskosti v učnih podatkih ali napačno prikazujejo ljudi in podrobnosti. Rezultate ocenite glede na predvideno uporabo, ljudem povejte, kadar je slika ustvarjena z umetno inteligenco, in ustvarjene vsebine ne obravnavajte kot dokaz.

## Preizkus gostujočega modela za pretvorbo besedila v slike

Če želite ustvarjati in urejati slike z aktualnim gostujočim modelom, si oglejte izbirni laboratorij [Modeli MAI za ustvarjanje slik](../../4-ComputerVision/X1-MAIVision/README.md). Potrebujete račun Azure, vsaka slika je plačljiva, preizkus v živo pa je bil 2026-12-11 izveden z enim modelom.

## Viri

* Članek o VQGAN-u: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* Članek o CLIP-u: [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->