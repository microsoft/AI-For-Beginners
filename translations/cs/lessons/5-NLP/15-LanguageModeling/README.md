# Jazykové modelování

Sémantické vektorové reprezentace, jako Word2Vec a GloVe, jsou ve skutečnosti prvním krokem k **jazykovému modelování** – vytváření modelů, které nějak *rozumějí* (nebo *reprezentují*) povahu jazyka.

## [Kvíz před přednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Hlavní myšlenkou jazykového modelování je trénovat modely nesupervidovaným způsobem na neoznačených datových sadách. To je důležité, protože máme k dispozici obrovské množství neoznačeného textu, zatímco množství označeného textu bude vždy omezené tím, kolik úsilí můžeme vynaložit na jeho označování. Nejčastěji můžeme vytvářet jazykové modely, které dokážou **předpovídat chybějící slova** v textu, protože náhodné slovo v textu lze snadno zamaskovat a použít jako trénovací vzorek.

## Trénování vektorových reprezentací

V předchozích příkladech jsme použili předtrénované sémantické vektorové reprezentace, ale je zajímavé zjistit, jak je lze natrénovat. Lze použít několik různých přístupů:

* **N-Gram** jazykové modelování, při němž předpovídáme token na základě N předchozích tokenů (N-gram)
* **Continuous Bag-of-Words** (CBoW), při němž předpovídáme prostřední token $W_0$ v posloupnosti tokenů $W_{-N}$, ..., $W_N$.
* **Skip-gram**, při němž předpovídáme množinu sousedních tokenů {$W_{-N},\dots, W_{-1}, W_1,\dots, W_N$} na základě prostředního tokenu $W_0$.

![obrázek z článku o převodu slov na vektory](../../../../../translated_images/cs/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Obrázek z [tohoto článku](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Ukázkové notebooky: Trénování modelu CBoW

Pokračujte v učení v následujících noteboocích:

* [Trénování CBoW Word2Vec pomocí TensorFlow](CBoW-TF.ipynb)
* [Trénování CBoW Word2Vec pomocí PyTorch](CBoW-PyTorch.ipynb)

## Trénování Word2Vec a FastText pomocí Gensim

Poté, co si sami napíšete trénovací smyčku, vyzkoušejte knihovnu, která ji obstará za vás. [Trénování Word2Vec a FastText pomocí Gensim](Embeddings-Gensim.ipynb), jehož původním přispěvatelem byl @pravin-python, trénuje vektorové reprezentace CBoW, skip-gram a FastText na datové sadě AG News. Zkoumá podobná slova, vizualizuje vektory, ukládá je a znovu načítá a porovnává zmrazené a dolaďované vektorové reprezentace v klasifikátoru zpráv.

Použijte Python 3.11 nebo 3.12 s Gensim 4.4.0. Nainstalujte [závislosti](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) tohoto notebooku v samostatném prostředí; soubor používá NumPy 1.26.4 a SciPy 1.17.1 společně. Úplné běhy na CPU v Linux Dockeru dne 2026-12-12 trvaly 143 sekund s Pythonem 3.11.18 a 151 sekund s Pythonem 3.12.16 při limitu čtyř CPU a výchozím nastavení dat a trénování. Jde o naměřené hodnoty, nikoli časové limity; na jiných počítačích může běh trvat déle. Notebook vysvětluje, jak pracuje s články, v nichž se nevyskytují žádná známá slova.

## Závěr

V předchozí lekci jsme viděli, že vektorové reprezentace slov fungují jako kouzlo! Teď víme, že trénování vektorových reprezentací slov není příliš složitý úkol a že bychom měli být schopni v případě potřeby natrénovat vlastní vektorové reprezentace slov pro text z konkrétní oblasti. 

## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Opakování a samostudium

* [Oficiální výukový materiál PyTorch o jazykovém modelování](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Oficiální výukový materiál TensorFlow o trénování modelu Word2Vec](https://www.TensorFlow.org/tutorials/text/word2vec).
* Viz [dokumentaci Gensim Word2Vec](https://radimrehurek.com/gensim/models/word2vec.html) s parametry trénování této knihovny.

## 🚀 [Zadání: Trénování modelu Skip-Gram](lab/README.md)

V laboratorní úloze vás vyzýváme, abyste upravili kód z této lekce a místo CBoW natrénovali model skip-gram. [Přečtěte si podrobnosti](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->