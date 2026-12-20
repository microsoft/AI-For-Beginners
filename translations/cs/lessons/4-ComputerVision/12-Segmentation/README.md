# Segmentace

Dříve jsme se seznámili s detekcí objektů, která nám umožňuje lokalizovat objekty na obrázku předpovídáním jejich *ohraničujících rámečků*. U některých úloh však nepotřebujeme pouze ohraničující rámečky, ale také přesnější lokalizaci objektů. Tato úloha se nazývá  **segmentace**.

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Segmentaci lze chápat jako **klasifikaci pixelů**, zatímco pro **každý** pixel obrázku musíme předpovědět jeho třídu (*pozadí* je přitom jednou z tříd). Existují dva hlavní algoritmy segmentace:

* **Sémantická segmentace** určuje pouze třídu pixelu a nerozlišuje mezi různými objekty stejné třídy
* **Instance segmentace** rozděluje třídy na jednotlivé instance.

Při instance segmentaci jsou tyto ovce různé objekty, zatímco při sémantické segmentaci jsou všechny ovce reprezentovány jednou třídou.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/cs/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Obrázek pochází z [tohoto blogového příspěvku](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Pro segmentaci existují různé neuronové architektury, všechny však mají stejnou strukturu. Svým způsobem se podobá autokodéru, o kterém jste se již učili, ale místo rozkladu původního obrázku je naším cílem rozložit **masku**. Síť pro segmentaci se tedy skládá z těchto částí:

* **Kodér** extrahuje příznaky ze vstupního obrázku
* **Dekodér** převádí tyto příznaky na **obrázek masky**, se stejnou velikostí a počtem kanálů odpovídajícím počtu tříd.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/cs/segm.92442f2cb42ff4fa.webp" width="80%">

> Obrázek pochází z [této publikace](https://arxiv.org/pdf/2001.05566.pdf)

Zvláštní zmínku si zaslouží ztrátová funkce používaná při segmentaci. U klasických autokodérů musíme měřit podobnost dvou obrázků, k čemuž můžeme použít střední kvadratickou chybu (MSE) V segmentaci představuje každý pixel cílového obrázku masky číslo třídy (zakódované metodou one-hot ve třetí dimenzi), proto musíme použít ztrátové funkce určené pro klasifikaci – ztrátu křížové entropie zprůměrovanou přes všechny pixely. Pokud je maska binární – **ztráta binární křížové entropie** (BCE) se použije.

> ✅ One-hot kódování je způsob, jak zakódovat označení třídy do vektoru, jehož délka odpovídá počtu tříd. Podívejte se na [tento článek](https://datagy.io/sklearn-one-hot-encode/) o této technice.

## Segmentace pro lékařské zobrazování

V této lekci si ukážeme segmentaci v praxi: natrénujeme síť, aby rozpoznávala lidské névy (známé také jako znaménka) na lékařských snímcích. Obrázky pocházejí z dermoskopické obrazové databáze PH², popsané v [článku Mendonçy a kolegů z roku 2013](https://doi.org/10.1109/EMBC.2013.6610779). Odkaz na předchozí archiv již není dostupný a nebylo ověřeno, zda je aktuální autorizované stažení dostupné ani jaké jsou jeho podmínky. Než budete pokračovat, přečtěte si poznámku o nastavení datové sady v jednom z notebooků. Tato datová sada obsahuje 200 obrázků tří tříd: typický névus, atypický névus a melanom. Ke všem obrázkům náleží také odpovídající **maska** vyznačující obrys névu.

> ✅ Tato technika se obzvlášť hodí pro tento typ lékařského zobrazování. Jaké další praktické využití vás napadá?

<img alt="navi" src="../../../../../translated_images/cs/navi.2f20b727910110ea.webp"/>

> Obrázek pochází z databáze PH<sup>2</sup> Database

Natrénujeme model, který oddělí libovolný névus od pozadí.

## ✍️ Cvičení: Sémantická segmentace

Otevřete níže uvedené notebooky a seznamte se s různými architekturami sémantické segmentace, vyzkoušejte si jejich použití a prohlédněte si je v praxi.

* [Sémantická segmentace v PyTorch](SemanticSegmentationPytorch.ipynb)
* [Sémantická segmentace v TensorFlow](SemanticSegmentationTF.ipynb)

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Závěr

Segmentace je velmi účinná technika klasifikace obrázků, která jde dál než ohraničující rámečky a umožňuje klasifikaci na úrovni pixelů. Používá se mimo jiné v lékařském zobrazování.

## 🚀 Výzva

Segmentace těla je jen jednou z běžných úloh, které lze provádět na obrázcích lidí. Mezi další důležité úlohy patří **detekce kostry** a **detekce pózy**. Vyzkoušejte [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) a zjistěte, jak lze knihovnu využít k detekci pózy.

## Opakování a samostudium

Tento [článek na Wikipedii](https://wikipedia.org/wiki/Image_segmentation) nabízí dobrý přehled různých využití této techniky. Sami se podrobněji seznamte s podobory instance segmentace a panoptické segmentace v této oblasti.

## [Zadání](lab/README.md)

V tomto praktickém cvičení vyzkoušejte **segmentaci lidského těla** pomocí [datové sady Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) z Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->