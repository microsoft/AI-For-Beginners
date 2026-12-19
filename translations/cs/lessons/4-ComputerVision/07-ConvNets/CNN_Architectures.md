# Známé architektury CNN

### VGG-16

VGG-16 je síť, která v roce 2014 dosáhla přesnosti 92,7 % při klasifikaci ImageNetu v kategorii top 5. Má následující strukturu vrstev:

![Vrstvy ImageNetu](../../../../../translated_images/cs/vgg-16-arch1.d901a5583b3a51ba.webp)

Jak vidíte, VGG se řídí tradiční pyramidovou architekturou, která se skládá z posloupnosti konvolučních a poolingových vrstev.

![Pyramida ImageNetu](../../../../../translated_images/cs/vgg-16-arch.64ff2137f50dd49f.webp)

> Obrázek z [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet je rodina modelů navržená organizací Microsoft Research v roce 2015. Hlavní myšlenkou ResNetu je použití **reziduálních bloků**:

<img src="../../../../../translated_images/cs/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Obrázek z [této studie](https://arxiv.org/pdf/1512.03385.pdf)

Důvodem použití přímého průchodu s identitou je, aby naše vrstva predikovala **rozdíl** mezi výsledkem předchozí vrstvy a výstupem reziduálního bloku – odtud název *reziduální*. Tyto bloky se trénují mnohem snadněji a skládáním mnoha takových bloků lze vytvořit velmi hluboké sítě (nejběžnější varianty jsou ResNet-50, ResNet-101 a ResNet-152, přičemž číslo označuje počet vrstev).

Tuto síť si můžete představit také tak, že dokáže přizpůsobit svou složitost datové sadě. Když síť začínáte trénovat, mají váhy zpočátku malé hodnoty a většina signálu prochází přímými vrstvami s identitou. Jak trénování postupuje a váhy se zvětšují, roste význam parametrů sítě a síť se přizpůsobuje tak, aby dosáhla potřebné vyjadřovací schopnosti a správně klasifikovala trénovací obrázky.

### Google Inception

Architektura Google Inception posouvá tuto myšlenku ještě o krok dál a každou vrstvu sítě vytváří jako kombinaci několika různých větví:

<img src="../../../../../translated_images/cs/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Obrázek z [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Zde je třeba zdůraznit roli konvolucí 1x1, protože na první pohled nedávají smysl. Proč bychom měli na obrázek aplikovat filtr 1x1? Je však třeba mít na paměti, že konvoluční filtry pracují také s několika hloubkovými kanály (původně s barvami RGB, v dalších vrstvách s kanály pro různé filtry), a konvoluce 1x1 se používá ke kombinování těchto vstupních kanálů pomocí různých trénovatelných vah. Lze ji také chápat jako podvzorkování (pooling) přes dimenzi kanálů.

Zde je [dobrý blogový příspěvek](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) na toto téma a [původní studie](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet je rodina modelů se zmenšenou velikostí, vhodných pro mobilní zařízení. Použijte je, pokud máte omezené zdroje a můžete obětovat trochu přesnosti. Jejich hlavní myšlenkou je takzvaná **hloubkově separovatelná konvoluce**, která umožňuje reprezentovat konvoluční filtry jako kombinaci prostorových konvolucí a konvoluce 1x1 přes hloubkové kanály. Tím se výrazně snižuje počet parametrů, takže je síť menší a také se snadněji trénuje s menším množstvím dat.

Zde je [dobrý blogový příspěvek o MobileNetu](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Závěr

V této lekci jste se seznámili s hlavním konceptem neuronových sítí pro počítačové vidění – konvolučními sítěmi. Architektury používané v praxi pro klasifikaci obrázků, detekci objektů a dokonce i generování obrázků jsou všechny založené na CNN, jen mají více vrstev a používají některé další triky při trénování.

## 🚀 Výzva

V doprovodných noteboocích najdete dole poznámky o tom, jak dosáhnout vyšší přesnosti. Proveďte několik experimentů a zjistěte, zda se vám podaří dosáhnout vyšší přesnosti.

## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Opakování a samostudium

Ačkoli se CNN nejčastěji používají pro úlohy počítačového vidění, obecně se dobře hodí k extrakci vzorů pevné velikosti. Pokud například pracujeme se zvuky, můžeme chtít použít CNN k vyhledávání určitých vzorů ve zvukovém signálu – v takovém případě by filtry byly jednorozměrné (a tato CNN by se nazývala 1D-CNN). Někdy se také používá 3D-CNN k extrakci příznaků ve vícerozměrném prostoru, například při rozpoznávání určitých událostí ve videu – CNN dokáže zachytit určité vzory změn příznaků v čase. Proveďte opakování a samostudium dalších úloh, které lze řešit pomocí CNN.

## [Zadání](lab/README.md)

V této laboratorní úloze máte klasifikovat různá plemena koček a psů. Tyto obrázky jsou složitější než datová sada MNIST, mají vyšší rozlišení a obsahují více než 10 tříd.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->