# Generativní adversariální sítě

V předchozí části jsme se dozvěděli o **generativních modelech**: modelech, které dokážou generovat nové obrázky podobné těm v trénovací datové sadě. VAE byl dobrým příkladem generativního modelu.

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Pokud se však pomocí VAE pokusíme vygenerovat něco opravdu smysluplného, například obraz v rozumném rozlišení, zjistíme, že trénování dobře nekonverguje. Pro tento případ použití bychom se měli seznámit s jinou architekturou, která je speciálně určena pro generativní modely – **generativními adversariálními sítěmi**, neboli GAN.

Hlavní myšlenkou GAN je trénovat proti sobě dvě neuronové sítě:

<img src="../../../../../translated_images/cs/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Obrázek od [Dmitrije Soshnikova](http://soshnikov.com)

> ✅ Trocha terminologie:
> * **Generátor** je síť, která přijme náhodný vektor a vytvoří z něj obrázek
> * **Diskriminátor** je síť, která přijme obrázek a má určit, zda jde o skutečný obrázek (z trénovací datové sady)nebo zda jej vygeneroval generátor. Jde v podstatě o klasifikátor obrázků.

### Diskriminátor

Architektura diskriminátoru se neliší od běžné sítě pro klasifikaci obrázků. V nejjednodušším případě může jít o plně propojený klasifikátor, ale pravděpodobněji to bude [konvoluční síť](../07-ConvNets/README.md).

> ✅ GAN založená na konvolučních sítích se nazývá [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

Diskriminátor CNN se skládá z následujících vrstev: několika konvolucí a operací pooling (s postupně se zmenšujícími prostorovými rozměry) a jedné či více plně propojených vrstev, které vytvoří „příznakový vektor“, a závěrečného binárního klasifikátoru.

> ✅ „Pooling“ v tomto kontextu označuje techniku, která zmenšuje velikost obrázku. „Poolingové vrstvy zmenšují rozměry dat tím, že slučují výstupy skupin neuronů v jedné vrstvě do jediného neuronu v následující vrstvě.“ – [zdroj](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generátor

Generátor je o něco složitější. Můžete si ho představit jako obrácený diskriminátor. Začíná latentním vektorem (namísto příznakového vektoru)a obsahuje plně propojenou vrstvu, která jej převede na požadovanou velikost/a tvar, po níž následují dekonvoluce a zvětšování rozlišení. To je podobné jako *dekodérová* část [autoenkodéru](../09-Autoencoders/README.md).

> ✅ Protože je konvoluční vrstva implementována jako lineární filtr, který prochází obrázkem, dekonvoluce je v podstatě podobná konvoluci a lze ji implementovat pomocí stejné logiky vrstev.

<img src="../../../../../translated_images/cs/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Obrázek od [Dmitrije Soshnikova](http://soshnikov.com)

### Trénování GAN

GAN se nazývají **adversariální** protože mezi generátorem a diskriminátorem probíhá neustálá soutěž. Během ní se zlepšují generátor i diskriminátor, takže se síť učí vytvářet stále lepší obrázky.

Trénování probíhá ve dvou fázích:

* **Trénování diskriminátoru**. Tento úkol je poměrně přímočarý: generátorem vytvoříme dávku obrázků, označíme je 0, což znamená falešný obrázek, a vezmeme dávku obrázků ze vstupní datové sady (označených jedničkou jako skutečné obrázky). Získáme tak nějakou *ztrátu diskriminátoru*, a provedeme zpětnou propagaci.
* **Trénování generátoru**. To je o něco složitější, protože neznáme očekávaný výstup generátoru přímo. Vezmeme celou síť GAN, která se skládá z generátoru následovaného diskriminátorem, předáme jí několik náhodných vektorů a očekáváme výsledek 1 (odpovídající skutečným obrázkům). Poté zmrazíme parametry diskriminátoru (protože v této fázi nechceme, aby se trénoval)a provedeme zpětnou propagaci.

Během tohoto procesu se ztráty generátoru ani diskriminátoru výrazně nesnižují. V ideálním případě by měly oscilovat, což by odpovídalo zlepšování výkonu obou sítí.

## ✍️ Cvičení: GAN

* [Sešit GAN v TensorFlow/Keras](GANTF.ipynb)
* [Sešit GAN v PyTorch](GANPyTorch.ipynb)

### Problémy při trénování GAN

Je známo, že trénování GAN je obzvlášť obtížné. Zde je několik problémů:

* **Kolaps režimů**. Generátor vytváří úzkou škálu obrázků, které dokážou oklamat diskriminátor, místo aby zachytil rozmanitost trénovacích dat.
* **Citlivost na hyperparametry**. Často se stává, že GAN vůbec nekonverguje, a pak náhlé snížení rychlosti učení vede ke konvergenci.
* Udržení **rovnováhy** mezi generátorem a diskriminátorem. V mnoha případech může ztráta diskriminátoru poměrně rychle klesnout na nulu, což generátoru znemožní další trénování. To můžeme řešit nastavením různých rychlostí učení pro generátor a diskriminátor nebo přeskočením trénování diskriminátoru, pokud je jeho ztráta již příliš nízká.
* Trénování obrázků ve **vysokém rozlišení**. Tento problém, který je obdobou potíží u autoenkodérů, vzniká proto, že rekonstrukce příliš mnoha vrstev konvoluční sítě vede k artefaktům. Obvykle se řeší takzvaným **postupným rozšiřováním**, při kterém se nejprve trénuje několik vrstev na obrázcích s nízkým rozlišením a poté se vrstvy „odblokují“ nebo přidají. Dalším řešením je přidat mezi vrstvy další propojení a trénovat několik rozlišení současně – podrobnosti najdete v tomto článku [Multi-Scale Gradient GANs](https://arxiv.org/abs/1903.06048) .

## Přenos stylu

GAN jsou skvělým způsobem, jak generovat umělecké obrázky. Další zajímavou technikou je takzvaný **přenos stylu**, který vezme jeden **obsahový obrázek**, a překreslí jej v jiném stylu pomocí filtrů z **stylového obrázku**. 

Funguje to následovně:
* Začneme obrázkem s náhodným šumem (nebo obsahovým obrázkem, ale pro pochopení je snazší začít s náhodným šumem)
* Naším cílem je vytvořit obrázek, který se bude podobat obsahovému i stylovému obrázku. To určí dvě ztrátové funkce:
   - **Ztráta obsahu** se počítá na základě příznaků extrahovaných CNN v některých vrstvách z aktuálního obrázku a obsahového obrázku
   - **Ztráta stylu** se chytře počítá mezi aktuálním obrázkem a stylovým obrázkem pomocí Gramových matic (více podrobností najdete v [ukázkovém sešitu](StyleTransfer.ipynb))
* Abychom obrázek vyhladili a odstranili šum, přidáme také **ztrátu variace**, která počítá průměrnou vzdálenost mezi sousedními pixely
* Hlavní optimalizační smyčka upravuje aktuální obrázek pomocí gradientního sestupu (nebo jiného optimalizačního algoritmu) aby minimalizovala celkovou ztrátu, což je vážený součet všech tří ztrát. 

## ✍️ Příklad: [Přenos stylu](StyleTransfer.ipynb)

## Moderní cesta: hostované obrazové modely

Dnes se mnoho generátorů a editorů obrázků zakládá na difuzních modelech namísto GAN. Difuzní model začíná náhodným šumem a postupně jej odstraňuje podle textového zadání. Pokud chcete vyzkoušet hostovaný model tohoto typu, nepovinná část [laboratoř obrazových modelů MAI](../X1-MAIVision/README.md) ukazuje, jak obrázky generovat a upravovat. Vyžaduje účet Azure, za každý obrázek se platí a byla živě otestována na jednom modelu dne 2026-12-11. Nenahrazuje tuto lekci: zde se naučíte, jak spolu generátor a diskriminátor soutěží při trénování.

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Závěr

V této lekci jste se dozvěděli o GAN a o tom, jak je trénovat. Také jste poznali specifické výzvy, se kterými se tento typ neuronové sítě může potýkat, a některé strategie, jak je překonat.

## 🚀 Výzva

Projděte si [sešit o přenosu stylu](StyleTransfer.ipynb) s vlastními obrázky.

## Opakování a samostudium

Další informace o GAN najdete v těchto zdrojích:

* Marco Pasini, [10 Lessons I Learned Training GANs for one Year](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), *de facto* architektura GAN, kterou stojí za to zvážit
* [Vytváření generativního umění pomocí GAN v Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Zadání

Znovu otevřete jeden ze dvou sešitů souvisejících s touto lekcí a natrénujte GAN na vlastních obrázcích. Co dokážete vytvořit?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->