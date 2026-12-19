# Autoenkodéry

Při trénování CNN je jedním z problémů potřeba velkého množství označených dat. V případě klasifikace obrázků je musíme ručně rozdělit do různých tříd.

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Mohli bychom však chtít k trénování extraktorů příznaků CNN použít nezpracovaná (neoznačená) data, což se nazývá **učení s vlastním dohledem**. Místo štítků použijeme trénovací obrázky jako vstup i výstup sítě. Hlavní myšlenkou **autoenkodéru** je, že budeme mít **síť kodéru** která převede vstupní obrázek do nějakého **latentního prostoru** (obvykle jde jen o vektor menší dimenze), a poté **síť dekodéru**, jejímž cílem je rekonstruovat původní obrázek.

> ✅ [autoenkodér](https://wikipedia.org/wiki/Autoencoder) je „typ umělé neuronové sítě používaný k učení efektivních kódování neoznačených dat“.

Protože autoenkodér trénujeme tak, aby zachytil co nejvíce informací z původního obrázku a umožnil jeho přesnou rekonstrukci, snaží se síť najít nejlepší **vložení** vstupních obrázků, které zachytí jejich význam.

![Schéma autoenkodéru](../../../../../translated_images/cs/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Obrázek z [blogu Keras](https://blog.keras.io/building-autoencoders-in-keras.html)

## Scénáře použití autoenkodérů

Rekonstrukce původních obrázků se sama o sobě nemusí zdát užitečná, existuje však několik scénářů, ve kterých jsou autoenkodéry obzvlášť užitečné:

* **Zmenšení dimenze obrázků pro vizualizaci** nebo **učení vektorových reprezentací obrázků**. Autoenkodéry obvykle poskytují lepší výsledky než PCA, protože zohledňují prostorovou povahu obrázků a hierarchické příznaky.
* **Odšumování**, tedy odstraňování šumu z obrázku. Šum obsahuje mnoho neužitečných informací, a proto jej autoenkodér nedokáže celý zachytit v poměrně malém latentním prostoru. Zachytí tak pouze důležitou část obrázku. Při trénování odšumovacích modelů vycházíme z původních obrázků a jako vstup autoenkodéru používáme obrázky s uměle přidaným šumem.
* **Superrozlišení**, tedy zvýšení rozlišení obrázku. Vycházíme z obrázků s vysokým rozlišením a jako vstup autoenkodéru použijeme obrázek s nižším rozlišením.
* **Generativní modely**. Po natrénování autoenkodéru lze část dekodéru použít k vytváření nových objektů z náhodných latentních vektorů.

## Variační autoenkodéry (VAE)

Tradiční autoenkodéry nějakým způsobem zmenšují dimenzi vstupních dat a hledají důležité příznaky vstupních obrázků. Latentní vektory však často nedávají příliš smysl. Například u datové sady MNIST není snadné určit, které číslice odpovídají různým latentním vektorům, protože blízké latentní vektory nemusí nutně odpovídat stejným číslicím.

Na druhou stranu, při trénování *generativních* modelů je lepší mít určitou představu o latentním prostoru. Tato myšlenka nás přivádí k **variačnímu autoenkodéru** (VAE).

VAE je autoenkodér, který se učí predikovat *statistické rozdělení* latentních parametrů, takzvané **latentní rozdělení**. Například můžeme chtít, aby latentní vektory měly normální rozdělení se střední hodnotou z<sub>mean</sub> a směrodatnou odchylkou z<sub>sigma</sub> (střední hodnota i směrodatná odchylka jsou vektory určité dimenze d). Kodér ve VAE se učí tyto parametry predikovat a dekodér pak vezme náhodný vektor z tohoto rozdělení a rekonstruuje objekt.

Shrnutí:

 * Ze vstupního vektoru predikujeme `z_mean` a `z_log_sigma` (místo samotné směrodatné odchylky predikujeme její logaritmus)
 * Vzorkujeme vektor `sample` z rozdělení N(z<sub>mean</sub>,exp(z<sub>log\_sigma</sub>))
 * Dekodér se pokusí dekódovat původní obrázek pomocí `sample` jako vstupního vektoru

 <img src="../../../../../translated_images/cs/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Obrázek z [tohoto blogového příspěvku](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) od Isaaka Dykemana

Variační autoenkodéry používají složitou ztrátovou funkci, která se skládá ze dvou částí:

* **Ztrátová funkce rekonstrukce** ukazuje, jak blízko je rekonstruovaný obrázek cílovému obrázku (může jít o střední kvadratickou chybu neboli MSE). Jde o stejnou ztrátovou funkci jako u běžných autoenkodérů.
* **Ztráta KL**, zajišťuje, že rozdělení latentních proměnných zůstane blízké normálnímu rozdělení. Vychází z pojmu [Kullbackovy–Leiblerovy divergence](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) – metriky pro odhad podobnosti dvou statistických rozdělení.

Jednou z důležitých výhod VAE je, že nám umožňují poměrně snadno generovat nové obrázky, protože víme, z jakého rozdělení vzorkovat latentní vektory. Pokud například natrénujeme VAE s dvourozměrným latentním vektorem na MNIST, můžeme pak měnit jeho složky a získávat různé číslice:

<img alt="vaemnist" src="../../../../../translated_images/cs/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Obrázek od [Dmitrije Soshnikova](http://soshnikov.com)

Všimněte si, jak obrázky přecházejí jeden v druhý, když začneme získávat latentní vektory z různých částí prostoru latentních parametrů. Tento prostor můžeme také vizualizovat ve 2D:

<img alt="vaemnist cluster" src="../../../../../translated_images/cs/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Obrázek od [Dmitrije Soshnikova](http://soshnikov.com)

## ✍️ Cvičení: autoenkodéry

Další informace o autoenkodérech najdete v těchto příslušných noteboocích:

* [Autoenkodéry v TensorFlow](AutoencodersTF.ipynb)
* [Autoenkodéry v PyTorch](AutoEncodersPyTorch.ipynb)

Část notebooku TensorFlow věnovaná VAE používá zastaralá API režimu výpočetního grafu a není kompatibilní s Keras 3. Aktuální implementaci najdete v [příkladu VAE v Keras](https://keras.io/examples/generative/vae/).

## Vlastnosti autoenkodérů

* **Specifické pro data** – fungují dobře pouze s typem obrázků, na kterém byly natrénovány. Pokud například natrénujeme síť pro superrozlišení na obrázcích květin, nebude dobře fungovat na portrétech. Síť totiž vytváří obrázky s vyšším rozlišením tím, že využívá jemné detaily příznaků naučených z trénovací datové sady.
* **Ztrátové** – rekonstruovaný obrázek není stejný jako původní. Povaha ztráty je určena *ztrátovou funkcí* použitou při trénování
* Pracují s **neoznačenými daty**

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Závěr

V této lekci jste se seznámili s různými typy autoenkodérů dostupnými odborníkům na AI. Naučili jste se je vytvářet a používat k rekonstrukci obrázků. Také jste se seznámili s VAE a jeho použitím ke generování nových obrázků.

## 🚀 Výzva

V této lekci jste se naučili používat autoenkodéry pro obrázky. Lze je však použít i pro hudbu! Podívejte se na projekt Magenta [MusicVAE](https://magenta.tensorflow.org/music-vae) který používá autoenkodéry k učení rekonstrukce hudby. Proveďte několik [experimentů](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) s touto knihovnou a zjistěte, co můžete vytvořit.

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Opakování a samostudium

Další informace o autoenkodérech najdete v těchto zdrojích:

* [Tvorba autoenkodérů v Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Blogový příspěvek na NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Variační autoenkodéry – vysvětlení](https://kvfrans.com/variational-autoencoders-explained/)
* [Podmíněné variační autoenkodéry](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Zadání

Na konci [tohoto notebooku s TensorFlow](AutoencodersTF.ipynb)najdete „úkol“ – použijte jej jako zadání.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->