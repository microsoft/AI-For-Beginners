# Előtanított nagy nyelvi modellek

Minden korábbi feladatunkban egy neurális hálózatot tanítottunk be egy adott feladat elvégzésére címkézett adathalmaz segítségével. Az olyan nagy transzformermodellek esetében, mint a BERT, önfelügyelt módon alkalmazzuk a nyelvi modellezést egy nyelvi modell létrehozására, amelyet aztán további, az adott tartományra jellemző tanítással egy konkrét későbbi feladatra specializálunk. Bebizonyosodott azonban, hogy a nagy nyelvi modellek számos feladatot bármilyen, az adott tartományra jellemző tanítás NÉLKÜL is képesek megoldani. Az ilyen modellek egyik családját így nevezik: **GPT**: Generatív előtanított transzformer.

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Szöveggenerálás és perplexitás

Azt az elképzelést, hogy egy neurális hálózat későbbi tanítás nélkül is képes általános feladatokat végezni, a következő tanulmány mutatja be: [A nyelvi modellek felügyelet nélküli többfeladatos tanulók](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) című tanulmány. A fő gondolat az, hogy sok más feladat modellezhető a következő segítségével: **szöveggenerálás**, mivel a szöveg megértése lényegében azt jelenti, hogy képesek vagyunk előállítani azt. Mivel a modellt hatalmas mennyiségű, az emberi tudást felölelő szövegen tanítják, sokféle témában is jártas lesz.

> A szöveg megértése és előállítása azt is jelenti, hogy valamennyit tudnunk kell a körülöttünk lévő világról. Az emberek is nagyrészt olvasás útján tanulnak, és a GPT-hálózat ebből a szempontból hasonló.

A szöveggeneráló hálózatok a következő szó valószínűségének előrejelzésével működnek: $$P(w_N)$$ A következő szó feltétel nélküli valószínűsége azonban megegyezik az adott szó szövegkorpuszbeli gyakoriságával. A GPT meg tudja adni a következő szó **feltételes valószínűségét** az előző szavak ismeretében: $$P(w_N | w_{n-1}, ..., w_0)$$

> A valószínűségekről bővebben olvashatsz a következő tananyagban: [Adattudomány kezdőknek tananyag](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

A nyelvet generáló modell minőségét a következő mérőszámmal határozhatjuk meg: **perplexitás**. Ez egy belső mérőszám, amely lehetővé teszi, hogy feladatspecifikus adathalmaz nélkül mérjük a modell minőségét. A következő fogalmon alapul: *egy mondat valószínűsége* – a modell nagy valószínűséget rendel egy olyan mondathoz, amely valósnak tűnik ((vagyis a modellt nem **zavarja össze** ), és alacsony valószínűséget rendel az olyan mondatokhoz, amelyek kevésbé értelmesek); (például: *Meg tudja azt csinálni?*). Ha valódi szövegkorpuszból származó mondatokat adunk a modellnek, azt várjuk, hogy nagy valószínűséget rendeljen hozzájuk, a **perplexitásuk pedig alacsony legyen**. Matematikailag a teszthalmaz normalizált inverz valószínűségeként definiáljuk:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Kipróbálhatod a szöveggenerálást a következővel: [Write With Transformer, a Hugging Face demója, amely a régebbi GPT-2 modelleket futtatja](https://transformer.huggingface.co/doc/gpt2-large)**. Ez egy régebbi demó, ezért lassú lehet, vagy időnként nem érhető el. Ebben a szerkesztőben kezdd el beírni a szöveget, majd nyomd meg a **[TAB]** billentyűt; ekkor többféle folytatást ajánl fel. Ha ezek túl rövidek, vagy nem vagy elégedett velük, nyomd meg újra a [TAB] billentyűt, és további lehetőségeket kapsz, köztük hosszabb szövegrészleteket is.

## A GPT egy modellcsalád

A GPT nem egyetlen modell, hanem az OpenAI által kifejlesztett és betanított modellek gyűjteménye: [OpenAI](https://openai.com). 

Íme három történelmi példa. Jól szemléltetik, hogyan fejlődött a modellcsalád, de nem azt javasolják, hogy ma melyik modellt használd:

| [GPT-2](https://openai.com/index/better-language-models/) (bejelentve: 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (ismertetve: 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (jelentve: 2023) |
| -- | -- | -- |
| Egy nagy, transzformer-alapú nyelvi modell 1,5 milliárd paraméterrel, amelyet 8 millió weboldalból álló adathalmazon tanítottak be. | Egy autoregresszív nyelvi modell (minden következő szót az előtte álló szavak alapján jelez előre) 175 milliárd paraméterrel. | Multimodális modell, amely képi és szöveges bemeneteket fogad, és szöveges kimenetet állít elő. A technikai jelentés nem közli a modell méretét. |

Az adatok a hivatkozott bejelentésből, tanulmányból és jelentésből származnak. Mivel a GPT-4-ről szóló jelentés nem közli a méretet, a GPT-4-re vonatkozó, idézett paraméterszámokat kezeld nem ellenőrzött adatként.

## Modell futtatása helyben vagy hosztolt telepítés használata

Kétféleképpen dolgozhatunk nyelvi modellel:

* **Helyi modell**: A modell a saját számítógépeden fut. A leckében található [példajegyzetfüzet](GPT-PyTorch.ipynb) ezt a megközelítést alkalmazza: letölti a következőt: [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), egy kis méretű, nyílt modellt (362 millió paraméter, Apache-2.0 licenc) amelyet arra tanítottak be, hogy megjósolja egy szöveg következő szavát, majd a Hugging Face `transformers` könyvtárával futtatja. Az eredeti OpenAI GPT, azaz a („GPT-1”, 2018) a történeti kiindulópont, de túl kicsi ahhoz, hogy kövesse a jegyzetfüzet utasításait. Nincs szükséged Azure-fiókra, előfizetésre vagy API-kulcsra.
* **Hosztolt modell**: Egy felhőszolgáltatás futtatja helyetted a modellt. A Microsoft Foundryban létrehozhatsz egy *telepítést* (egy elnevezett modellvégpontot) a saját Azure-előfizetésedben, és név alapján hívhatod meg. Ez a lehetőség nem kötelező, Azure-előfizetés szükséges hozzá, és pénzbe kerülhet. A szolgáltatás a modelleket egy [közzétett kivezetési ütemterv](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)szerint vonja ki a forgalomból, így előfordulhat, hogy egy tanulmányban vagy régebbi oktatóanyagban említett modell már nem érhető el. Ellenőrizd, hogy melyik modellt és verziót használja a telepítésed, és mikor vonják ki.

További lehetőségek: futtass egy kis modellt a számítógépeden a [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md)segítségével, vagy próbálj ki egy hosztolt telepítést a [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Prompttervezés

Mivel a GPT-t hatalmas mennyiségű adaton tanították be a nyelv és a kód megértésére, kimeneteket állít elő a bemenetekre, azaz a (promptokra). A promptok a GPT bemenetei vagy lekérdezései, amelyekkel utasításokat adunk a modelleknek az általuk elvégzendő feladatokra. A kívánt eredmény eléréséhez a leghatékonyabb promptot kell megfogalmazni, amihez a megfelelő szavak, formátumok, kifejezések vagy akár szimbólumok kiválasztása szükséges. Ezt a megközelítést [prompttervezésnek](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Ez a dokumentáció](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) további információkat nyújt a prompttervezésről.

## ✍️ Példajegyzetfüzet: [Kísérletezés egy GPT-stílusú modellel](GPT-PyTorch.ipynb)

A tanulást a következő jegyzetfüzetekkel folytathatod:

* [Szöveggenerálás egy kis méretű GPT-stílusú modellel és a Hugging Face Transformers segítségével](GPT-PyTorch.ipynb)

## Összegzés

Az új, általános célú, előtanított nyelvi modellek nem csupán a nyelv szerkezetét modellezik, hanem hatalmas mennyiségű természetes nyelvi szöveget is tartalmaznak. Ezért hatékonyan használhatók egyes NLP-feladatok megoldására nulla- vagy néhány példás beállításban.

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->