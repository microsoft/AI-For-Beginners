# Embeddingy

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Při trénování klasifikátorů založených na BoW nebo TF/IDF jsme pracovali s vysokodimenzionálními vektory typu bag-of-words o délce `vocab_size`a výslovně jsme převáděli nízkodimenzionální vektory poziční reprezentace na řídkou reprezentaci one-hot. Tato reprezentace one-hot však není paměťově efektivní. Každé slovo je navíc zpracováváno nezávisle na ostatních, tj. vektory zakódované metodou one-hot nevyjadřují žádnou sémantickou podobnost mezi slovy.

Účelem **embeddingu** je reprezentovat slova hustými vektory nižší dimenze, které nějakým způsobem odrážejí sémantický význam slova. Později probereme, jak vytvářet smysluplné slovní embeddingy, ale prozatím o nich uvažujme jako o způsobu, jak snížit dimenzi vektoru slova.

Vrstva embeddingu tedy přijímá jako vstup slovo a vytváří výstupní vektor zadané `embedding_size`. `Linear` vrstvě, ale místo vektoru zakódovaného metodou one-hot může jako vstup přijímat číslo slova, takže se vyhneme vytváření velkých vektorů zakódovaných metodou one-hot.

Použitím vrstvy embeddingu jako první vrstvy v síti našeho klasifikátoru můžeme přejít od modelu bag-of-words k modelu **embedding bag** , v němž nejprve převedeme každé slovo v textu na odpovídající embedding a poté vypočítáme nějakou agregační funkci nad všemi těmito embeddingy, například `sum`, `average` nebo `max`.  

![Obrázek znázorňující klasifikátor s embeddingy pro pět slov v sekvenci.](../../../../../translated_images/cs/embedding-classifier-example.b77f021a7ee67eee.webp)

> Obrázek od autora

## ✍️ Cvičení: Embeddingy

Pokračujte v učení v následujících noteboocích:
* [Embeddingy v PyTorch](EmbeddingsPyTorch.ipynb)
* [Embeddingy v TensorFlow](EmbeddingsTF.ipynb)

## Sémantické embeddingy: Word2Vec

Vrstva embeddingu se naučila mapovat slova na vektorovou reprezentaci, tato reprezentace však nemusela mít příliš velký sémantický význam. Bylo by užitečné naučit se takovou vektorovou reprezentaci, aby si podobná slova nebo synonyma odpovídala vektory, které jsou si podle určité vektorové vzdálenosti blízké (např. podle eukleidovské vzdálenosti).

K tomu potřebujeme předtrénovat model embeddingů specifickým způsobem na rozsáhlém souboru textů. Jedna z metod trénování sémantických embeddingů se nazývá [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Je založena na dvou hlavních architekturách, které se používají k vytvoření distribuované reprezentace slov:

 - **Kontinuální bag-of-words** (CBoW) — v této architektuře trénujeme model, aby předpovídal slovo na základě okolního kontextu. Pro n-gram $(W_{-2},W_{-1},W_0,W_1,W_2)$, je cílem modelu předpovědět $W_0$ z $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** obrací úlohu CBoW: pomocí aktuálního slova předpovídá slova v jeho okolním kontextu.

CBoW je rychlejší, zatímco skip-gram je pomalejší, ale lépe reprezentuje málo častá slova.

![Obrázek znázorňující algoritmy CBoW a Skip-Gram pro převod slov na vektory.](../../../../../translated_images/cs/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Obrázek z [tohoto článku](https://arxiv.org/pdf/1301.3781.pdf)

Předtrénované embeddingy Word2Vec (a také další podobné modely, například GloVe,) lze použít také místo vrstvy embeddingu v neuronových sítích. Musíme se však vypořádat se slovníky, protože slovník použitý k předtrénování modelu Word2Vec/GloVe se pravděpodobně liší od slovníku v našem textovém korpusu. Podívejte se do výše uvedených notebooků, kde zjistíte, jak lze tento problém vyřešit.

## Kontextové embeddingy

Jedním z hlavních omezení tradičních předtrénovaných reprezentací embeddingů, jako je Word2Vec, je problém rozlišování významu slov. Předtrénované embeddingy sice dokážou zachytit část významu slov v kontextu, ale všechny možné významy jednoho slova jsou zakódovány do stejného embeddingu. To může způsobovat problémy v navazujících modelech, protože mnoho slov, například „play“, má různé významy podle kontextu, ve kterém se používají.

Například slovo „play“ má v těchto dvou různých větách zcela odlišný význam:

- Šel jsem na **divadelní představení** v divadle.
- John si chce **hrát** se svými přáteli.

Výše uvedené předtrénované embeddingy reprezentují oba tyto významy slova „play“ stejným embeddingem. Abychom toto omezení překonali, potřebujeme vytvářet embeddingy založené na **jazykovém modelu**, , který je trénován na rozsáhlém textovém korpusu a *ví* , jak lze slova skládat dohromady v různých kontextech. Projednávání kontextových embeddingů přesahuje rámec tohoto tutoriálu, ale vrátíme se k nim později v kurzu při probírání jazykových modelů.

## Závěr

V této lekci jste se dozvěděli, jak vytvářet a používat vrstvy embeddingů v TensorFlow a PyTorch, aby lépe zachycovaly sémantické významy slov.

## 🚀 Výzva

Word2Vec se používá v řadě zajímavých aplikací, včetně generování textů písní a poezie. Podívejte se na [tento článek](https://www.politetype.com/blog/word2vec-color-poems) , který popisuje, jak autor pomocí Word2Vec generoval poezii. Podívejte se také na [toto video Dana Shiffmanna](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) a seznamte se s jiným vysvětlením této techniky. Pak zkuste tyto techniky použít na vlastní textový korpus, třeba získaný z Kaggle.

## Volitelné rozšíření: Porovnání embeddingů na vlastním počítači

Pokud chcete porovnat moderní model embeddingů s prostým modelem bag-of-words, vyzkoušejte volitelnou laboratoř [Porovnání embeddingů s lokálním modelem](../../X-Extras/X4-Embeddings/README.md) . Spouští malý model pomocí Foundry Local na vašem počítači, nevyžaduje účet ani klíč a stáhne přibližně 495 MB pouze tehdy, pokud s tím souhlasíte. Na ničem jiném v kurzu nezávisí.

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Opakování a samostudium

Přečtěte si tento článek o Word2Vec: [Efektivní odhadování reprezentací slov ve vektorovém prostoru](https://arxiv.org/pdf/1301.3781.pdf)

## [Zadání: Notebooky](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->