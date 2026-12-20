# Mechanismy pozornosti a transformery

## [Kvíz před přednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Jedním z nejdůležitějších problémů v oblasti NLP je **strojový překlad**, zásadní úloha, na níž stojí nástroje jako Google Translate. V této části se zaměříme na strojový překlad neboli obecněji na jakoukoli *sekvenčně-sekvenční* úlohu (která se také nazývá **transdukce vět**).

U RNN se sekvenčně-sekvenční úloha implementuje pomocí dvou rekurentních sítí, přičemž jedna síť, **kodér**, zhušťuje vstupní sekvenci do skrytého stavu, zatímco druhá síť, **dekodér**, rozvine tento skrytý stav do přeloženého výsledku. Tento přístup má několik problémů:

* Konečný stav kodérové sítě si obtížně uchovává začátek věty, což vede ke špatné kvalitě modelu u dlouhých vět
* Všechna slova v sekvenci mají na výsledek stejný vliv. Ve skutečnosti však mají určitá slova ve vstupní sekvenci často větší vliv na sekvenční výstupy než jiná.

**Mechanismy pozornosti** umožňují vážit kontextový vliv každého vstupního vektoru na každou výstupní predikci RNN. Implementují se vytvářením přímých spojení mezi mezilehlými stavy vstupní RNN a výstupní RNN. Tímto způsobem při generování výstupního symbolu y<sub>t</sub>bereme v úvahu všechny vstupní skryté stavy h<sub>i</sub>s různými váhovými koeficienty &alpha;<sub>t,i</sub>.

![Obrázek znázorňující kodér/dekodér s vrstvou aditivní pozornosti](../../../../../translated_images/cs/encoder-decoder-attention.7a726296894fb567.webp)

> Model kodéru a dekodéru s mechanismem aditivní pozornosti v [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), citováno z [tohoto blogového příspěvku](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Matice pozornosti {&alpha;<sub>i,j</sub>} vyjadřuje míru, s jakou se určitá vstupní slova podílejí na generování daného slova ve výstupní sekvenci. Níže je příklad takové matice:

![Obrázek znázorňující ukázkové zarovnání nalezené modelem RNNsearch-50, převzatý z Bahdanau - arviz.org](../../../../../translated_images/cs/bahdanau-fig3.09ba2d37f202a6af.webp)

> Obrázek z [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (obr. 3)

Mechanismy pozornosti stojí za velkou částí současného či téměř současného nejmodernějšího stavu v NLP. Přidání pozornosti však výrazně zvyšuje počet parametrů modelu, což vedlo k problémům se škálováním RNN. Klíčovým omezením škálování RNN je rekurentní povaha modelů, která ztěžuje dávkové zpracování a paralelizaci trénování. V RNN je třeba každý prvek sekvence zpracovat v pořadí, takže jej nelze snadno paralelizovat.

![Kodér čte čínské znaky, zatímco dekodér vytváří anglickou frázi „Knowledge is power“.](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Obrázek z [blogu Google](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Přijetí mechanismů pozornosti spolu s tímto omezením vedlo ke vzniku modelů Transformer, které dnes známe a používáme, od BERT (2018) až po rodinu velkých jazykových modelů GPT.

## Modely Transformer

Jednou z hlavních myšlenek transformerů je vyhnout se sekvenční povaze RNN a vytvořit model, který lze při trénování paralelizovat. Toho se dosahuje implementací dvou myšlenek:

* poziční kódování
* použití mechanismu self-attention k zachycení vzorců namísto RNN (nebo CNN) (proto se článek představující transformery jmenuje *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### Poziční kódování/Embedding

Myšlenka pozičního kódování je následující. 
1. Při použití RNN je relativní pozice tokenů určena počtem kroků, a proto ji není třeba explicitně reprezentovat. 
2. Jakmile však přejdeme k mechanismu pozornosti, musíme znát relativní pozice tokenů v sekvenci. 
3. Abychom získali poziční kódování, doplníme sekvenci tokenů o sekvenci pozic tokenů v sekvenci (tj. o sekvenci čísel 0, 1, 2, ...; na obrázku níže se začíná počítat od 1, což funguje stejně).
4. Poté smícháme pozici tokenu s vektorem embeddingu tokenu. Abychom pozici (celé číslo) převedli na vektor, můžeme použít různé přístupy:

* Trénovatelný embedding, podobně jako u tokenů. Tento přístup zde použijeme. Nad tokeny i jejich pozicemi použijeme embeddingové vrstvy, čímž získáme vektory embeddingů stejných rozměrů, které pak sečteme.
* Funkce pevného pozičního kódování, jak byla navržena v původním článku.

<img src="../../../../../translated_images/cs/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Obrázek autora

Výsledný poziční embedding reprezentuje původní token i jeho pozici v sekvenci.

### Vícehlavá self-attention

Dále potřebujeme zachytit některé vzorce v naší sekvenci. K tomu transformery používají **self-attention** mechanismus, což je v podstatě aplikace pozornosti na stejnou sekvenci jako na vstupu i výstupu. Použití self-attention nám umožňuje zohlednit **kontext** ve větě a zjistit, která slova spolu souvisejí. Například nám umožňuje zjistit, na která slova odkazují koreference, například *ono*, a také zohlednit kontext:

![Ve větě „The animal didn't cross the street because it was too tired“ je pozornost od slova „it“ nejsilnější u slova „animal“. Když se „tired“ změní na „wide“, je nejsilnější u slova „street“.](../../../../../translated_images/cs/CoreferenceResolution.861924d6d384a7d6.webp)

> Obrázek z [blogu Google](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

V transformerech používáme **vícehlavou pozornost** abychom síti umožnili zachytit několik různých typů závislostí, např. dlouhodobé oproti krátkodobým vztahům mezi slovy, koreference oproti jiným vztahům atd.

[Notebook TensorFlow](TransformersTF.ipynb) obsahuje další podrobnosti o implementaci vrstev transformeru.

### Pozornost kodéru a dekodéru

V transformerech se pozornost používá na dvou místech:

* Zachycení vzorců ve vstupním textu pomocí self-attention
* Pro překlad sekvence – jde o vrstvu pozornosti mezi kodérem a dekodérem.

Pozornost kodéru a dekodéru je velmi podobná mechanismu pozornosti používanému v RNN, jak je popsáno na začátku této části. Tato animovaná ukázka vysvětluje roli pozornosti kodéru a dekodéru.

![Animovaný GIF znázorňující, jak probíhá vyhodnocování v modelech Transformer.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Protože se každá vstupní pozice mapuje nezávisle na každou výstupní pozici, mohou transformery paralelizovat lépe než RNN, což umožňuje mnohem větší a výraznější jazykové modely. Každá hlava pozornosti se může naučit různé vztahy mezi slovy, které zlepšují navazující úlohy zpracování přirozeného jazyka.

## BERT

**BERT** (Obousměrné reprezentace kodéru z transformerů) je velmi rozsáhlá vícevrstvá síť Transformer s 12 vrstvami pro *BERT-base*, a 24 pro *BERT-large*. Model se nejprve předtrénuje na rozsáhlém korpusu textových dat (Wikipedie + knihy) pomocí učení bez učitele (predikcí maskovaných slov ve větě). Během předtrénování model vstřebá značnou míru porozumění jazyku, kterou pak lze využít s jinými datovými sadami pomocí dolaďování. Tento proces se nazývá **transfer learning**.

![BERT dostane větu s maskovaným slovem a předpoví toto slovo na základě výstupu na pozici masky.](../../../../../translated_images/cs/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Obrázek [zdroj](http://jalammar.github.io/illustrated-bert/)

## ✍️ Cvičení: Transformery

Pokračujte ve studiu v následujících noteboocích:

* [Transformery v PyTorch](TransformersPyTorch.ipynb)
* [Transformery v TensorFlow](TransformersTF.ipynb)

## Závěr

V této lekci jste se seznámili s transformery a mechanismy pozornosti, což jsou základní nástroje výbavy NLP. Existuje mnoho variant architektur Transformerů, včetně BERT, DistilBERT, BigBird, GPT a dalších, které lze doladit. Balíček [HuggingFace](https://github.com/huggingface/) poskytuje repozitář pro trénování mnoha těchto architektur pomocí PyTorch. Transformers v5 již TensorFlow nepodporuje, proto [Notebook TensorFlow](TransformersTF.ipynb) implementuje blok transformeru pomocí Keras a nepoužívá modely Hugging Face.

## 🚀 Výzva

## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Opakování a samostudium

* [Blogový příspěvek](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), který vysvětluje klasický článek [Attention is all you need](https://arxiv.org/abs/1706.03762) o transformerech.
* [Série blogových příspěvků](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) o transformerech, která podrobně vysvětluje architekturu.

## [Zadání](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->