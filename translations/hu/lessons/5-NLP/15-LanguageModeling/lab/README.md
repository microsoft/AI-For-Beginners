# Skip-Gram modell betanítása

Laborfeladat innen [AI for Beginners tananyag](https://github.com/microsoft/ai-for-beginners).

## Feladat

Ebben a laborfeladatban arra kérünk, hogy taníts be egy Word2Vec-modellt a Skip-Gram technikával. Taníts be egy beágyazási réteget tartalmazó hálózatot, amely a szomszédos szavakat jósolja meg egy $N$-tokenes szélességű Skip-Gram-ablakban. Használhatod a [ennek a leckének a kódját](../CBoW-TF.ipynb), és kissé módosíthatod.

## Az adathalmaz

Bármilyen könyvet használhatsz. Sok ingyenes szöveget találsz a [Project Gutenberg](https://www.gutenberg.org/)oldalán; például itt közvetlenül elérhető [Alice Csodaországban](https://www.gutenberg.org/files/11/11-0.txt)) című műve Lewis Carrolltól. Vagy használhatod Shakespeare drámáit, amelyeket a következő kóddal szerezhetsz be:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Fedezd fel!

Ha van időd, és szeretnél mélyebben elmerülni a témában, próbálj meg néhány dolgot megvizsgálni:

* Hogyan befolyásolja a beágyazás mérete az eredményeket?
* Hogyan befolyásolják a különböző szövegstílusok az eredményt?
* Válassz néhány nagyon különböző típusú szót és azok szinonimáit, készítsd el a vektoros reprezentációikat, használd a PCA-t a dimenziók 2-re csökkentéséhez, majd ábrázold őket egy 2D-s térben. Látsz valamilyen mintázatot?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->