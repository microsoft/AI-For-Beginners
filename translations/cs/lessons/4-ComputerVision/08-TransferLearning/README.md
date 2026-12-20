# Předtrénované sítě a transfer learning

Trénování konvolučních neuronových sítí může zabrat spoustu času a vyžaduje velké množství dat. Většinu času však zabere učení nejvhodnějších nízkoúrovňových filtrů, které síť může použít k extrakci vzorů z obrázků. Nabízí se přirozená otázka – můžeme použít neuronovou síť natrénovanou na jedné datové sadě a přizpůsobit ji klasifikaci jiných obrázků, aniž bychom museli provádět celý trénovací proces?

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Tento přístup se nazývá **transfer learning**, protože přenášíme určité znalosti z jednoho modelu neuronové sítě do jiného. Při transfer learningu obvykle začínáme s předtrénovaným modelem, který byl natrénován na nějaké rozsáhlé datové sadě obrázků, například **ImageNet**. Tyto modely už dokážou dobře extrahovat různé příznaky z obecných obrázků a v mnoha případech lze dosáhnout dobrých výsledků pouhým vytvořením klasifikátoru nad takto extrahovanými příznaky.

> ✅ Termín transfer learning se používá i v jiných akademických oborech, například ve vzdělávání. Označuje proces, při kterém se znalosti z jedné oblasti využívají v jiné.

## Předtrénované modely jako extraktory příznaků

Konvoluční sítě, o kterých jsme mluvili v předchozí části, obsahují řadu vrstev, z nichž každá má extrahovat z obrázku určité příznaky, počínaje nízkoúrovňovými kombinacemi pixelů (jako jsou vodorovné/svislé čáry nebo tahy), až po složitější kombinace příznaků odpovídající například oku nebo plameni. Pokud konvoluční neuronovou síť natrénujeme na dostatečně rozsáhlé datové sadě obecných a rozmanitých obrázků, měla by se naučit extrahovat tyto společné příznaky.

Keras i PyTorch obsahují funkce pro snadné načtení předtrénovaných vah neuronových sítí pro některé běžné architektury. Většina z nich byla natrénována na obrázcích z ImageNetu. Nejčastěji používané architektury jsou popsány na stránce [Architektury konvolučních sítí](../07-ConvNets/CNN_Architectures.md) z předchozí lekce. Zejména můžete zvážit použití některé z následujících architektur:

* **VGG-16/VGG-19** jsou poměrně jednoduché modely, které přesto dosahují dobré přesnosti, a proto se hodí jako první volba pro vyzkoušení transfer learningu. Jsou však velké (váhy modelu VGG-16 mají přibližně 500 MB), takže u skutečných projektů často dosáhnete lepší přesnosti vzhledem k velikosti modelu s novějšími architekturami, jako je ResNet.
* **ResNet** je rodina modelů, kterou v roce 2015 navrhla společnost Microsoft Research. Má více vrstev než VGG, ale obvykle dosahuje vyšší přesnosti a vyžaduje méně parametrů.
* **MobileNet** je rodina modelů s menší velikostí, vhodných pro mobilní zařízení. Použijte je, pokud máte omezené zdroje a můžete obětovat trochu přesnosti.

Zde jsou ukázkové příznaky extrahované sítí VGG-16 z obrázku kočky:

![Příznaky extrahované sítí VGG-16](../../../../../translated_images/cs/features.6291f9c7ba3a0b95.webp)

## Datová sada Kočky vs. psi

V tomto příkladu použijeme datovou sadu [Kočky a psi](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), která se velmi podobá scénáři klasifikace obrázků z reálného světa.

## ✍️ Cvičení: Transfer learning

Podívejme se na transfer learning v praxi v příslušných noteboocích:

* [Transfer learning – PyTorch](TransferLearningPyTorch.ipynb)
* [Transfer learning – TensorFlow](TransferLearningTF.ipynb)

## Vizualizace nepřátelské kočky

Předtrénovaná neuronová síť obsahuje různé vzory ve svém *mozku*, včetně představ o tom, jak vypadá **ideální kočka** (i ideální pes, ideální zebra atd.). Bylo by zajímavé nějak **tento obrázek vizualizovat**. Není to však jednoduché, protože vzory jsou rozptýlené napříč vahami sítě a navíc uspořádané do hierarchické struktury.

Jedním z přístupů je začít s náhodným obrázkem a pak zkusit použít techniku **optimalizace pomocí gradientního sestupu** k jeho úpravě tak, aby si síť začala myslet, že jde o kočku. 

![Smyčka optimalizace obrázku](../../../../../translated_images/cs/ideal-cat-loop.999fbb8ff306e044.webp)

Pokud to však uděláme, získáme něco velmi podobného náhodnému šumu. Je to proto, že *existuje mnoho způsobů, jak přimět síť, aby si myslela, že vstupní obrázek představuje kočku*, včetně takových, které z vizuálního hlediska nedávají smysl. Ačkoli tyto obrázky obsahují mnoho vzorů typických pro kočku, nic nezaručuje, že budou vizuálně rozpoznatelné.

Výsledek můžeme vylepšit přidáním dalšího členu do ztrátové funkce, kterému se říká **ztráta variability**. Jde o metriku, která vyjadřuje, nakolik se sousední pixely obrázku podobají. Minimalizace ztráty variability obrázek vyhlazuje a odstraňuje šum, čímž odhaluje vizuálně působivější vzory. Zde je příklad takových „ideálních“ obrázků, které jsou s vysokou pravděpodobností klasifikovány jako kočka a zebra:

![Ideální kočka](../../../../../translated_images/cs/ideal-cat.203dd4597643d6b0.webp) | ![Ideální zebra](../../../../../translated_images/cs/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Ideální kočka* | *Ideální zebra*

Podobný přístup lze použít k provádění takzvaných **nepřátelských útoků** na neuronovou síť. Představte si, že chceme neuronovou síť oklamat a přimět ji, aby psa považovala za kočku. Vezmeme-li obrázek psa, který síť rozpozná jako psa, můžeme jej pomocí optimalizace gradientním sestupem trochu upravovat, dokud jej síť nezačne klasifikovat jako kočku:

![Obrázek psa](../../../../../translated_images/cs/original-dog.8f68a67d2fe0911f.webp) | ![Obrázek psa klasifikovaného jako kočka](../../../../../translated_images/cs/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Původní obrázek psa* | *Obrázek psa klasifikovaného jako kočka*

Kód pro zopakování výše uvedených výsledků najdete v tomto notebooku:

* [Ideální a nepřátelská kočka – TensorFlow](AdversarialCat_TF.ipynb)
## Závěr

Pomocí transfer learningu můžete rychle sestavit klasifikátor pro vlastní úlohu klasifikace objektů a dosáhnout vysoké přesnosti. Vidíte, že složitější úlohy, které nyní řešíme, vyžadují vyšší výpočetní výkon a nelze je snadno vyřešit na procesoru. V příští části vyzkoušíme odlehčenější implementaci a natrénujeme stejný model s menšími výpočetními nároky, což povede jen k mírně nižší přesnosti.

## 🚀 Výzva

V doprovodných noteboocích najdete dole poznámky o tom, že transfer learning funguje nejlépe s poněkud podobnými trénovacími daty (například s novým druhem zvířete). Experimentujte s úplně novými typy obrázků a zjistěte, jak dobře nebo špatně si vaše modely transfer learningu vedou.

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Opakování a samostudium

Přečtěte si [TrainingTricks.md](TrainingTricks.md) a prohlubte si znalosti o dalších způsobech trénování modelů.

## [Zadání](lab/README.md)

V tomto cvičení použijeme skutečnou [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) datovou sadu domácích mazlíčků se 37 plemeny koček a psů a sestavíme klasifikátor využívající transfer learning.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->