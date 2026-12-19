# Trénování modelu Skip-Gram

Laboratorní úkol z kurikula [AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Úkol

V této laboratorní úloze vás vyzýváme, abyste natrénovali model Word2Vec pomocí techniky Skip-Gram. Natrénujte síť s embeddingem, která bude předpovídat sousední slova v okně Skip-Gram o šířce $N$tokenů. Můžete použít [kód z této lekce](../CBoW-TF.ipynb), a trochu jej upravit.

## Datová sada

Můžete použít jakoukoli knihu. Spoustu bezplatných textů najdete na [Project Gutenberg](https://www.gutenberg.org/), například zde najdete přímý odkaz na dílo [Alenka v říši divů](https://www.gutenberg.org/files/11/11-0.txt)) od Lewise Carrolla. Nebo můžete použít Shakespearovy hry, které získáte pomocí následujícího kódu:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Prozkoumejte!

Pokud máte čas a chcete se tématu věnovat hlouběji, zkuste prozkoumat několik věcí:

* Jak velikost embeddingu ovlivňuje výsledky?
* Jak různé styly textu ovlivňují výsledky?
* Vyberte několik velmi odlišných typů slov a jejich synonym, získejte jejich vektorové reprezentace, pomocí PCA snižte počet dimenzí na 2 a vykreslete je ve 2D prostoru. Vidíte nějaké vzory?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->