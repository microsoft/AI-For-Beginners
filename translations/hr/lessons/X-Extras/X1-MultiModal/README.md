# Multimodalne mreže

Nakon uspjeha modela transformera u rješavanju zadataka obrade prirodnog jezika, slične su arhitekture primijenjene na računalni vid. Multimodalni modeli kombiniraju različite vrste podataka, kao što su slike i tekst. U ovoj lekciji predstavljamo CLIP, koji povezuje slike s tekstom, a zatim i generatore koji stvaraju slike iz teksta: DALL·E (povučeni model, sačuvan kao povijesni primjer) i hostane modele za pretvaranje teksta u sliku koji su ga zamijenili.

## Kontrastivno predtreniranje jezika i slike (CLIP)

Osnovna je ideja CLIP-a usporediti tekstualne upite sa slikom i utvrditi koliko slika odgovara upitu.

![CLIP koristi zasebne kodere za slike i tekst kako bi usporedio uparene prikaze](../../../../../translated_images/hr/clip-arch.b3dbf20b4e8ed8be.webp)

> *Slika iz [objave na blogu OpenAI-ja o CLIP-u](https://openai.com/index/clip/)*

Model se trenira na slikama s interneta i njihovim opisima. Za svaku seriju uzimamo N parova (slika i tekst), i pretvaramo ih u vektorske prikaze I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Zatim se ti prikazi međusobno uparuju. Funkcija gubitka definirana je tako da maksimizira kosinusnu sličnost između vektora koji odgovaraju jednom paru (npr. I<sub>i</sub> i T<sub>i</sub>), a minimizira kosinusnu sličnost između svih ostalih parova. Zato se ovaj pristup naziva **kontrastivnim**.

Model CLIP i biblioteka dostupni su u [repozitoriju OpenAI-ja na GitHubu](https://github.com/openai/CLIP). Pristup je opisan u [objavi na blogu OpenAI-ja o CLIP-u](https://openai.com/index/clip/), a detaljnije u radu [Učenje prenosivih vizualnih modela iz nadzora prirodnim jezikom](https://arxiv.org/pdf/2103.00020.pdf).

Nakon predtreniranosti modelu možemo zadati slike i tekstualne upite da bismo dobili ocjene sličnosti. Primjena funkcije softmax na ocjene daje relativne vrijednosti za zadane kandidate, a ne kalibrirane vjerojatnosti da je opis točan. Ocjene i predviđanja ovise o odabranim upitima i alternativama. CLIP se može koristiti za nekoliko zadataka:

**Klasifikacija slika**

Pretpostavimo da trebamo razvrstati slike u kategorije, primjerice mačke, psi i ljudi. U tom slučaju modelu možemo zadati sliku i niz tekstualnih upita: "*slika mačke*", "*slika psa*", "*slika čovjeka*". Odaberite upit s najvišom ocjenom sličnosti, imajući na umu da među ponuđenim mogućnostima možda nema točnog opisa.

![Isti dijagram CLIP-a: svaka se slika uspoređuje sa svakim tekstualnim upitom u tablici; za klasifikaciju se odabire najviša ocjena u retku pojedine slike](../../../../../translated_images/hr/clip-class.3af42ef0b2b19369.webp)

> *Slika iz [objave na blogu OpenAI-ja o CLIP-u](https://openai.com/index/clip/)*

**Pretraživanje slika na temelju teksta**

Možemo učiniti i suprotno. Ako imamo zbirku slika, modelu možemo zadati tu zbirku i tekstualni upit – tada će nam vratiti sliku koja je najsličnija zadanom upitu.

## ✍️ Primjer: [Korištenje CLIP-a za klasifikaciju i pretraživanje slika](Clip.ipynb)

Otvorite bilježnicu [Clip.ipynb](Clip.ipynb) da biste vidjeli CLIP na djelu.

## Generiranje slika pomoću VQGAN+CLIP

CLIP se može koristiti i za **generiranje slika** iz tekstualnog upita. Da bismo to učinili, potreban nam je **generativni model** koji može generirati slike na temelju zadanog vektora. Jedan se takav model zove [VQGAN](https://compvis.github.io/taming-transformers/) (generativna suparnička mreža s vektorskom kvantizacijom).

Pristup VQGAN kombinira konvolucijski koder i dekoder slika s naučenom **knjigom kodova**, zbirkom dijelova slika koji se mogu ponovno koristiti. Tijekom treniranja, **diskriminator** temeljen na izrescima pomaže dekoderu stvarati realistične detalje. Diskriminator je mreža koja procjenjuje izgleda li svaki izrezak slike stvarno. Autoregresijski transformer zatim uči predviđati nizove unosa iz knjige kodova, čime izvorni rad generira nove slike. Zasebna optimizacija vođena CLIP-om može koristiti dekoder bez uzorkovanja iz tog transformera.

Saznajte više o VQGAN-u na [mrežnoj stranici Taming Transformers](https://compvis.github.io/taming-transformers/) .

Ni VQGAN ni uobičajeni GAN ne jamče koherentnu sliku za svaki unos. Navođenje pomoću CLIP-a omogućuje usmjeravanje generiranja prema tekstualnom opisu, ali ne jamči da će mu rezultat odgovarati.

![Generator stvara sliku koju CLIP uspoređuje s tekstualnim upitom; usporedba usmjerava optimizaciju](../../../../../translated_images/hr/vqgan.5027fe05051dfa31.webp)

Da bismo generirali sliku koja odgovara tekstualnom upitu, počinjemo s nasumičnim vektorom kodiranja koji se propušta kroz VQGAN kako bi se dobila slika. Zatim CLIP izračunava funkciju gubitka koja pokazuje koliko slika odgovara tekstualnom upitu. Cilj je potom minimizirati taj gubitak, koristeći povratno prostiranje za prilagodbu parametara ulaznog vektora.

Biblioteka koja je implementirala VQGAN+CLIP zvala se [Pixray](https://github.com/pixray/pixray). Njezina se glavna grana nije mijenjala od 2022., stoga je smatrajte povijesnim primjerom, a ne alatom za početak rada.

![Slika koju je izradio Pixray](../../../../../translated_images/hr/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Slika koju je izradio Pixray](../../../../../translated_images/hr/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Slika koju je izradio Pixray](../../../../../translated_images/hr/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Slika generirana prema upitu *akvarelni portret izbliza mladog učitelja književnosti s knjigom* | Slika generirana prema upitu *uljni portret izbliza mlade učiteljice informatike s računalom* | Slika generirana prema upitu *uljni portret izbliza starijeg učitelja matematike ispred školske ploče*

> Slike iz zbirke **Umjetni učitelji** koju je sastavio [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (povučen) i ono što ga je zamijenilo

DALL·E je bila prva široko poznata obitelj modela OpenAI-ja za pretvaranje teksta u sliku. Model je **povučen**, pa ga danas ne možete pokrenuti. Ipak ga vrijedi poznavati kao povijesni primjer jer su dvije verzije koristile dvije različite ideje.

* **DALL·E 1** ([objavi](https://openai.com/index/dall-e/)) bila je verzija GPT-3 s 12 milijardi parametara. Čitala je tekst i sliku kao jedan niz tokena pa je tekstualni upit mogla nastaviti tokenima slike.
* **DALL·E 2** ([objavi](https://openai.com/index/dall-e-2/)) koristio je **difuzijski model** vođen CLIP-ovim ugradnjama slika, umjesto jednim nizom tokena. Difuzijski model počinje s nasumičnim šumom i postupno ga uklanja. Pogledajte [istraživački opis autora](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

OpenAI-jeva [stranica o zastarijevanju](https://developers.openai.com/api/docs/deprecations) (pročitana 2026-12-11) navodi `dall-e-2` i `dall-e-3` s datumom gašenja 12. svibnja 2026. te kao zamjenu upućuje na svoj vodič za generiranje slika. Na stranici Microsoft Learn s [popisom modela koji se izravno prodaju putem Azurea](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (pročitanoj 2026-12-11) više se ne navodi nijedan model DALL·E. Nismo uspjeli potvrditi kada je DALL·E 1 prestao biti dostupan.

### Današnji modeli za pretvaranje teksta u sliku

U okruženju Microsoft Foundry modeli za pretvaranje teksta u sliku danas uglavnom dolaze iz dviju obitelji: OpenAI-jevi modeli **gpt-image** i Microsoftovi modeli **MAI-Image** . Na gore navedenoj stranici Learn navedeni su modeli gpt-image, a neobavezni laboratorij za [modele MAI za slike](../../4-ComputerVision/X1-MAIVision/README.md) koristi API MAI-Image.

Po čemu se razlikuju od pristupa iz 2021. i 2022.? Difuzija, ideja na kojoj se temeljio DALL·E 2, danas je uobičajena osnova generatora slika, a Microsoft opisuje MAI-Image 2.7 kao model temeljen na difuziji u svojoj [kartici modela](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (PDF koji smo pregledali datiran je u studeni 2026.). Nismo pronašli usporediv opis arhitekture za modele gpt-image, pa ne iznosimo takvu tvrdnju. Lakše je provjeriti dvije praktične razlike: trenutačni modeli mogu i **uređivati** sliku koju im zadate, a pozivate ih kao hostanu uslugu putem vlastite implementacije, umjesto da sami pokrećete model.

Nazivi modela i datumi brzo se mijenjaju, pa je ova tablica trenutačni prikaz, a ne preporuka. Prije korištenja bilo kojeg modela provjerite [raspored povlačenja modela u okruženju Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) .

**Modeli za generiranje slika u prosincu 2026.** (Microsoft Learn, pročitano 2026-12-11)

| Model | Faza | Datum povlačenja |
|---|---|---|
| gpt-image-1 | pretpregled | 2026-10-28 (već povučen) |
| gpt-image-1-mini | opća dostupnost | 2027-04-07 |
| gpt-image-1.5 | opća dostupnost | 2027-06-16 |
| gpt-image-2 | opća dostupnost | 2027-10-21 |
| gpt-image-2.5-flare | opća dostupnost | 2027-09-09 |
| gpt-image-2.5-sunburst | opća dostupnost | 2027-09-09 |
| MAI-Image-2.6 i 2.6-Flash | opća dostupnost u rasporedu povlačenja, pretpregled na stranici s modelima | 2027-05-01 |
| MAI-Image-2.7 i 2.7-Flash | pretpregled | nije navedeno |

Datumi za vlastiti API OpenAI-ja mogu se razlikovati od datuma za Azure. Primjerice, OpenAI-jeva stranica o zastarijevanju navodi `gpt-image-2` s datumom gašenja 10. veljače 2027., koji je raniji od gore navedenog datuma za Azure. Uvijek provjerite platformu koju ćete koristiti. Nismo uspjeli potvrditi ni jesu li svi modeli dostupni novim korisnicima ili je potrebna registracija; Microsoftova [stranica o ograničenom pristupu](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) navodi da je registracija potrebna samo za modele označene kao modeli s ograničenim pristupom.

### Pretvaranje teksta u video

Modeli mogu generirati i kratke videozapise iz teksta. Najpoznatiji je OpenAI-jev Sora. OpenAI-jev [članak pomoći](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (pročitan 2026-12-11) navodi da su web-verzija i aplikacija Sora ukinute 26. travnja 2026., a API Sora 24. rujna 2026. Na istoj stranici o zastarijevanju navodi se `sora-2` bez izravne zamjene. Ipak, na stranici s modelima Microsoft Learn još je istoga dana bio opisan `sora-2` kao „u pretpregledu”, a datum njegova gašenja na Azureu nismo uspjeli provjeriti. Budući da se izvori ne slažu, ova lekcija ne koristi niti preporučuje video model.

## Slike iz 2023.

Ove su tri slike izrađene u lipnju 2023. pomoću DALL·E 2, koji je sada povučen. Pokazuju što su generatori slika tada mogli; ako želite ponoviti eksperiment, upotrijebite aktualni model.

![Akvarelni portret izbliza mladog učitelja književnosti koji drži knjigu](../../../../../translated_images/hr/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Uljni portret izbliza mlade učiteljice informatike s računalom](../../../../../translated_images/hr/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Uljni portret starijeg učitelja matematike koji stoji ispred školske ploče](../../../../../translated_images/hr/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Lipanj 2023., DALL·E 2 (povučen). Upit: *akvarelni portret izbliza mladog učitelja književnosti s knjigom* | Lipanj 2023., DALL·E 2 (povučen). Upit: *uljni portret izbliza mlade učiteljice informatike s računalom* | Lipanj 2023., DALL·E 2 (povučen). Upit: *uljni portret izbliza starijeg učitelja matematike ispred školske ploče*

Generirane slike mogu odražavati pristranosti u podacima za treniranje ili pogrešno prikazivati ljude i detalje. Procijenite jesu li rezultati prikladni za namjeravanu upotrebu, obavijestite ljude kada je slika generirana umjetnom inteligencijom i nemojte generirani sadržaj smatrati dokazom.

## Isprobavanje hostanog modela za pretvaranje teksta u sliku

Ako želite generirati i uređivati slike pomoću aktualnog hostanog modela, pogledajte neobavezni laboratorij za [modele MAI za slike](../../4-ComputerVision/X1-MAIVision/README.md). Potreban je račun za Azure, svaka se slika naplaćuje, a 2026-12-11 uživo je testiran jedan model.

## Literatura

* Rad o VQGAN-u: [Taming Transformers za sintezu slika visoke razlučivosti](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* Rad o CLIP-u: [Učenje prenosivih vizualnih modela iz nadzora prirodnim jezikom](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->