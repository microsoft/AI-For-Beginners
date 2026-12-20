# Konvoluční neuronové sítě

Již dříve jsme viděli, že neuronové sítě umí dobře pracovat s obrázky a že i jednovrstvý perceptron dokáže s přijatelnou přesností rozpoznávat ručně psané číslice z datové sady MNIST. Datová sada MNIST je však velmi specifická: všechny číslice jsou uprostřed obrázku, což úlohu zjednodušuje.

## [Kvíz před přednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/13)

V reálném životě chceme rozpoznávat objekty na obrázku bez ohledu na jejich přesnou polohu. Počítačové vidění se liší od obecné klasifikace, protože když se snažíme na obrázku najít určitý objekt, prohledáváme obraz a hledáme určité **vzory** a jejich kombinace. Když například hledáme kočku, můžeme nejprve hledat vodorovné čáry, které by mohly tvořit vousky, a pak nám určitá kombinace vousků může napovědět, že jde skutečně o obrázek kočky. Důležitá je relativní poloha a přítomnost určitých vzorů, nikoli jejich přesná poloha na obrázku.

K extrakci vzorů použijeme pojem **konvolučních filtrů**. Jak víte, obrázek je reprezentován jako 2D matice nebo 3D tenzor s barevnou hloubkou. Použití filtru znamená, že vezmeme relativně malou **matici jádra filtru** a pro každý pixel původního obrázku vypočítáme vážený průměr s okolními body. Můžeme si to představit jako malé okénko, které se posouvá po celém obrázku a vypočítává průměr pixelů podle vah v matici jádra filtru.

![Filtr pro svislé hrany](../../../../../translated_images/cs/filter-vert.b7148390ca0bc356.webp) | ![Filtr pro vodorovné hrany](../../../../../translated_images/cs/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Obrázek od Dmitrije Soshnikova

Pokud například na číslice MNIST aplikujeme filtry 3×3 pro svislé a vodorovné hrany, můžeme získat zvýrazněná místa (např. vysoké hodnoty) tam, kde se v původním obrázku nacházejí svislé a vodorovné hrany. Tyto dva filtry tedy můžeme použít k „vyhledávání“ hran. Podobně můžeme navrhnout různé filtry pro hledání jiných vzorů nízké úrovně:

<img src="../../../../../translated_images/cs/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Obrázek z [sady filtrů Leung-Malik](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Místo toho, abychom filtry navrhovali ručně k extrakci určitých vzorů, můžeme síť navrhnout tak, aby se vzory naučila automaticky. To je jedna z hlavních myšlenek CNN.

## Hlavní myšlenky CNN

Fungování CNN vychází z následujících důležitých myšlenek:

* Konvoluční filtry dokážou extrahovat vzory
* Síť můžeme navrhnout tak, aby se filtry trénovaly automaticky
* Stejný přístup můžeme použít k hledání vzorů ve vlastnostech vyšší úrovně, nejen v původním obrázku. Extrakce příznaků v CNN tak pracuje s hierarchií příznaků, počínaje kombinacemi pixelů nízké úrovně až po kombinace částí obrázku vyšší úrovně.

![Hierarchická extrakce příznaků](../../../../../translated_images/cs/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Obrázek z [článku Hislopa-Lynche](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), založeného na [jejich výzkumu](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Cvičení: Konvoluční neuronové sítě

Pokračujme ve zkoumání fungování konvolučních neuronových sítí a toho, jak můžeme vytvořit trénovatelné filtry. Projdeme si přitom příslušné notebooky:

* [Konvoluční neuronové sítě – PyTorch](ConvNetsPyTorch.ipynb)
* [Konvoluční neuronové sítě – TensorFlow](ConvNetsTF.ipynb)

## Pyramidová architektura

Většina CNN používaných ke zpracování obrázků se řídí takzvanou pyramidovou architekturou. První konvoluční vrstva aplikovaná na původní obrázky má obvykle relativně malý počet filtrů (8-16), které odpovídají různým kombinacím pixelů, například vodorovným/a svislým čarám tahů. Na další úrovni zmenšíme prostorové rozměry sítě a zvýšíme počet filtrů, což odpovídá většímu počtu možných kombinací jednoduchých příznaků. S každou další vrstvou, když se přibližujeme k výslednému klasifikátoru, se prostorové rozměry obrázku zmenšují a počet filtrů roste.

Jako příklad se podívejme na architekturu VGG-16, sítě, která v roce 2014 dosáhla přesnosti 92,7 % v klasifikaci ImageNet top-5:

![Vrstvy ImageNet](../../../../../translated_images/cs/vgg-16-arch1.d901a5583b3a51ba.webp)

![Pyramida ImageNet](../../../../../translated_images/cs/vgg-16-arch.64ff2137f50dd49f.webp)

> Obrázek z [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Nejznámější architektury CNN

[Pokračujte ve studiu nejznámějších architektur CNN](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->