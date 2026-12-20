# Trénovanie modelu Skip-Gram

Laboratórne zadanie z [učebných osnov AI pre začiatočníkov](https://github.com/microsoft/ai-for-beginners).

## Úloha

V tomto laboratórnom cvičení vás vyzývame, aby ste natrénovali model Word2Vec pomocou techniky Skip-Gram. Natrénujte sieť s vektorovými reprezentáciami na predpovedanie susedných slov v $N$-tokenovom okne Skip-Gram. Môžete použiť [kód z tejto lekcie](../CBoW-TF.ipynb), ktorý stačí mierne upraviť.

## Súbor údajov

Môžete použiť ľubovoľnú knihu. Množstvo bezplatných textov nájdete na [Project Gutenberg](https://www.gutenberg.org/), napríklad tu je priamy odkaz na [Alicu v krajine zázrakov](https://www.gutenberg.org/files/11/11-0.txt)) od Lewisa Carrolla. Alebo môžete použiť Shakespearove hry, ktoré získate pomocou nasledujúceho kódu:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Preskúmajte!

Ak máte čas a chcete sa tejto téme venovať hlbšie, skúste preskúmať niekoľko vecí:

* Ako ovplyvňuje veľkosť vektorových reprezentácií výsledky?
* Ako ovplyvňujú výsledky rôzne štýly textu?
* Vyberte niekoľko veľmi odlišných typov slov a ich synonymá, získajte ich vektorové reprezentácie, pomocou PCA znížte počet dimenzií na 2 a vykreslite ich v 2D priestore. Vidíte nejaké vzory?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->