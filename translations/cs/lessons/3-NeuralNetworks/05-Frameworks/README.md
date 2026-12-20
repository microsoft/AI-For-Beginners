# Frameworky pro neuronové sítě

Jak už víme, abychom mohli efektivně trénovat neuronové sítě, musíme dělat dvě věci:

* Provádět operace s tenzory, např. násobit, sčítat a počítat některé funkce, jako je sigmoid nebo softmax
* Počítat gradienty všech výrazů, abychom mohli provádět optimalizaci pomocí gradientního sestupu

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Zatímco `numpy` knihovna zvládne první část, potřebujeme nějaký mechanismus pro výpočet gradientů. V [našem frameworku](../04-OwnFramework/OwnFramework.ipynb) který jsme vytvořili v předchozí části, jsme museli všechny derivační funkce ručně naprogramovat uvnitř metody `backward` , která provádí zpětnou propagaci. Ideálně by nám framework měl umožnit počítat gradienty *libovolného výrazu* , který dokážeme definovat.

Další důležitou věcí je možnost provádět výpočty na GPU nebo jiných specializovaných výpočetních jednotkách, jako je například [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Trénování hlubokých neuronových sítí vyžaduje *mnoho* výpočtů a možnost paralelizovat je na GPU je velmi důležitá.

> ✅ **Paralelizovat** výpočet znamená provádět nezávislé části současně, například na mnoha výpočetních jednotkách v rámci jednoho GPU nebo na více zařízeních.

Dva široce používané frameworky pro neuronové sítě jsou [TensorFlow](https://www.tensorflow.org/) a [PyTorch](https://pytorch.org/). Oba nabízejí operace s tenzory a automatickou diferenciaci. [Keras](https://keras.io/keras_3/) nabízí rozhraní vyšší úrovně pro tvorbu a trénování modelů; Keras 3 může jako svůj backend používat TensorFlow, PyTorch nebo JAX. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) nabízí nástroje vyšší úrovně pro trénování v PyTorch.

Rozhraní nízké úrovně | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
Rozhraní vysoké úrovně| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 může také běžet nad PyTorch nebo JAX, takže tato tabulka uvádí obvyklé dvojice, nikoli jediné možné.

**Rozhraní nízké úrovně** v obou frameworcích umožňují vytvářet takzvané **výpočetní grafy**. Tento graf definuje, jak vypočítat výstup (obvykle ztrátovou funkci) pro zadané vstupní parametry; pokud je GPU k dispozici, lze výpočet přesunout na něj. Existují funkce pro derivování tohoto výpočetního grafu a výpočet gradientů, které lze následně použít k optimalizaci parametrů modelu.

**Rozhraní vysoké úrovně** usnadňují vytváření a trénování neuronových sítí. Jednoduchý model může tvořit posloupnost vrstev, zatímco složitější modely mohou mít větvení nebo sdílené vrstvy. Keras nabízí `fit` metodu; jiné knihovny mohou své trénovací rozhraní organizovat jinak.

Rozhraní vysoké úrovně umožňuje velmi rychle vytvářet běžné neuronové sítě, aniž byste se museli zabývat mnoha detaily. Rozhraní nízké úrovně zároveň nabízí mnohem větší kontrolu nad trénováním, a proto se hojně používá ve výzkumu při práci s novými architekturami neuronových sítí.

Důležité je také vědět, že obě rozhraní můžete používat společně. Například můžete pomocí rozhraní nízké úrovně vytvořit vlastní architekturu síťové vrstvy a potom ji použít ve větší síti sestavené a natrénované pomocí rozhraní vysoké úrovně. Nebo můžete pomocí rozhraní vysoké úrovně definovat síť jako posloupnost vrstev a následně k optimalizaci použít vlastní trénovací smyčku nízké úrovně. Obě rozhraní používají stejné základní koncepty a jsou navržena tak, aby dobře spolupracovala.

## Studium

V tomto kurzu nabízíme většinu obsahu pro PyTorch i TensorFlow. Můžete si vybrat preferovaný framework a projít si pouze odpovídající notebooky. Pokud si nejste jisti, který framework zvolit, přečtěte si na internetu diskuse o tématu **PyTorch versus TensorFlow**. Pro lepší představu se můžete podívat na oba frameworky.

Kde to bude možné, budeme kvůli jednoduchosti používat rozhraní vysoké úrovně. Domníváme se však, že je důležité pochopit fungování neuronových sítí od základů, proto začneme prací s rozhraním nízké úrovně a tenzory. Pokud se ale chcete rychle pustit do práce a nechcete věnovat mnoho času učení těchto podrobností, můžete je přeskočit a rovnou přejít k notebookům s rozhraním vysoké úrovně.

## ✍️ Cvičení: Frameworky

Pokračujte ve studiu v následujících noteboocích:

Rozhraní nízké úrovně | [Notebook TensorFlow+Keras](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
Rozhraní vysoké úrovně| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Po seznámení s frameworky si zopakujme pojem přeučení.

# Přeučení

Přeučení je v oblasti strojového učení mimořádně důležitý pojem a je velmi důležité mu správně porozumět!

Uvažujme následující problém: aproximaci 5 bodů (znázorněných pomocí `x` v grafech níže):

![lineární](../../../../../translated_images/cs/overfit1.f24b71c6f652e59e.webp) | ![přeučení](../../../../../translated_images/cs/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Lineární model, 2 parametry** | **Nelineární model, 7 parametrů**
Chyba na trénovacích datech = 5,3 | Chyba na trénovacích datech = 0
Chyba na validačních datech = 5,1 | Chyba na validačních datech = 20

* Vlevo vidíme dobrou aproximaci přímkou. Protože je počet parametrů přiměřený, model správně zachytí rozložení bodů.
* Vpravo je model příliš výkonný. Protože máme jen 5 bodů a model má 7 parametrů, může se přizpůsobit tak, aby procházel všemi body, a chyba na trénovacích datech tak bude nulová. Modelu to však brání pochopit správný vzor v datech, takže chyba na validačních datech je velmi vysoká.

Je velmi důležité najít správnou rovnováhu mezi složitostí modelu (počtem parametrů) a počtem trénovacích vzorků.

## Proč dochází k přeučení

  * Nedostatek trénovacích dat
  * Příliš výkonný model
  * Příliš mnoho šumu ve vstupních datech

## Jak rozpoznat přeučení

Jak vidíte na grafu výše, přeučení lze rozpoznat podle velmi nízké chyby na trénovacích datech a vysoké chyby na validačních datech. Během trénování obvykle pozorujeme, že obě chyby začnou klesat; v určitém okamžiku se však chyba na validačních datech může přestat snižovat a začít růst. To je známka přeučení a ukazatel toho, že bychom v tomto okamžiku měli trénování nejspíš zastavit (nebo alespoň pořídit snímek modelu).

![přeučení](../../../../../translated_images/cs/Overfitting.408ad91cd90b4371.webp)

## Jak předcházet přeučení

Pokud zjistíte, že dochází k přeučení, můžete udělat některou z následujících věcí:

 * Zvětšit množství trénovacích dat
 * Snížit složitost modelu
 * Použít nějakou [regularizační techniku](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), například [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), kterým se budeme zabývat později.

## Přeučení a kompromis mezi zkreslením a rozptylem

Přeučení je ve skutečnosti případ obecnějšího statistického problému zvaného [kompromis mezi zkreslením a rozptylem](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Pokud zvážíme možné zdroje chyb v našem modelu, můžeme rozlišit dva typy chyb:

* **Chyby způsobené zkreslením** vznikají, když náš algoritmus nedokáže správně zachytit vztah mezi trénovacími daty. Může k nim docházet proto, že náš model není dostatečně výkonný (**nedotrénování**).
* **Chyby způsobené rozptylem**, vznikají, když model místo smysluplného vztahu aproximuje šum ve vstupních datech (**přeučení**).

Z hlediska kompromisu mezi zkreslením a rozptylem model s vysokým rozptylem zachycuje šum v trénovacích datech, takže chyba na trénovacích datech může dál klesat, zatímco chyba na validačních datech začne růst. **Předčasné zastavení** znamená ukončit trénování, když se chyba na validačních datech přestane zlepšovat. Dalším způsobem, jak omezit přeučení, je regularizace. Ani jedna z těchto metod nezaručuje, že model bude dobře generalizovat.

## Závěr

V této lekci jste se seznámili s rozdíly mezi různými rozhraními dvou nejpopulárnějších frameworků pro umělou inteligenci, TensorFlow a PyTorch. Kromě toho jste se naučili o velmi důležitém tématu: přeučení.

## 🚀 Výzva

V přiložených noteboocích najdete dole „úkoly“; projděte si notebooky a úkoly vyřešte.

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Opakování a samostudium

Zjistěte si více o následujících tématech:

- TensorFlow
- PyTorch
- Přeučení

Položte si následující otázky:

- Jaký je rozdíl mezi TensorFlow a PyTorch?
- Jaký je rozdíl mezi přeučením a nedotrénováním?

## [Zadání](lab/README.md)

V tomto cvičení máte pomocí plně propojených sítí s jednou nebo více vrstvami vyřešit dva klasifikační problémy v PyTorch nebo TensorFlow.

* [Pokyny](lab/README.md)
* [Notebook](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->